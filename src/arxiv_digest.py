#!/usr/bin/env python3
"""Build a daily robotics research digest from the public arXiv Atom API."""

from __future__ import annotations

import argparse
import html
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from dataclasses import asdict, dataclass
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from typing import Iterable

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (
    HRFlowable,
    KeepTogether,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
)

ROOT = Path(__file__).resolve().parents[1]
REPORTS = ROOT / "reports"
DOCS = ROOT / "docs"
ATOM = "http://www.w3.org/2005/Atom"
ARXIV = "http://arxiv.org/schemas/atom"
API_URL = "https://export.arxiv.org/api/query"
USER_AGENT = "ws-arxiv-robotics-digest/1.0 (public research digest)"
MAX_RESULTS = 500
LOOKBACK_DAYS = 4
ARCHIVE_LIMIT = 10

CATEGORY_QUERY = " OR ".join(
    ["cat:cs.RO", "cat:eess.SY", "cat:cs.AI", "cat:cs.CV", "cat:cs.LG"]
)

TOPIC_TERMS: dict[str, tuple[str, ...]] = {
    "Manipulation & Grasping": (
        "manipulation", "grasp", "grasping", "dexterous", "tactile", "in-hand",
        "contact-rich", "pick-and-place", "assembly",
    ),
    "Motion Planning & Control": (
        "motion planning", "trajectory planning", "path planning", "robot control",
        "model predictive control", "mpc", "whole-body control", "control policy",
    ),
    "Perception & SLAM": (
        "slam", "localization", "mapping", "robot perception", "visual odometry",
        "scene understanding", "3d reconstruction", "sensor fusion",
    ),
    "Navigation & Autonomy": (
        "robot navigation", "mobile robot", "autonomous navigation", "path following",
        "obstacle avoidance", "autonomous driving", "unmanned aerial", "uav",
    ),
    "Learning & Embodied AI": (
        "robot learning", "robotic learning", "embodied ai", "embodied intelligence",
        "vision-language-action", "vla model", "imitation learning", "reinforcement learning",
    ),
    "Multi-Robot Systems": (
        "multi-robot", "multi robot", "swarm robotics", "robot collaboration",
        "cooperative robots", "fleet coordination",
    ),
    "Humanoids & Legged Robots": (
        "humanoid", "legged robot", "quadruped", "bipedal", "locomotion",
        "walking robot", "soft robotics", "wearable robotics",
    ),
}

FLAT_TERMS = tuple(term for terms in TOPIC_TERMS.values() for term in terms)


@dataclass(frozen=True)
class Paper:
    arxiv_id: str
    title: str
    authors: tuple[str, ...]
    abstract: str
    published: str
    updated: str
    categories: tuple[str, ...]
    topics: tuple[str, ...]
    score: int
    url: str


def parse_datetime(value: str) -> datetime:
    return datetime.fromisoformat(value.replace("Z", "+00:00")).astimezone(timezone.utc)


def parse_feed(xml_data: bytes, now: datetime | None = None) -> list[Paper]:
    """Parse recent robotics-relevant papers from an arXiv Atom response."""
    now = now or datetime.now(timezone.utc)
    cutoff = now - timedelta(days=LOOKBACK_DAYS)
    root = ET.fromstring(xml_data)
    papers: list[Paper] = []
    seen: set[str] = set()

    for entry in root.findall(f"{{{ATOM}}}entry"):
        identifier = entry.findtext(f"{{{ATOM}}}id", default="")
        match = re.search(r"arxiv\.org/abs/(.+?)(?:v\d+)?$", identifier)
        if not match:
            continue
        arxiv_id = match.group(1)
        if arxiv_id in seen:
            continue
        seen.add(arxiv_id)

        published_raw = entry.findtext(f"{{{ATOM}}}published", default="")
        updated_raw = entry.findtext(f"{{{ATOM}}}updated", default=published_raw)
        try:
            published = parse_datetime(published_raw)
        except ValueError:
            continue
        if published < cutoff or published > now + timedelta(hours=1):
            continue

        title = clean_text(entry.findtext(f"{{{ATOM}}}title", default=""))
        abstract = clean_text(entry.findtext(f"{{{ATOM}}}summary", default=""))
        searchable_title = title.lower()
        searchable_text = f"{title} {abstract}".lower()
        topics = tuple(
            topic
            for topic, terms in TOPIC_TERMS.items()
            if any(term in searchable_text for term in terms)
        )
        title_hits = sum(term in searchable_title for term in FLAT_TERMS)
        abstract_hits = sum(term in searchable_text for term in FLAT_TERMS)
        score = title_hits * 3 + abstract_hits
        if not topics or score == 0:
            continue

        authors = tuple(
            clean_text(author.findtext(f"{{{ATOM}}}name", default=""))
            for author in entry.findall(f"{{{ATOM}}}author")
        )
        categories = tuple(
            category.get("term", "")
            for category in entry.findall(f"{{{ATOM}}}category")
            if category.get("term")
        )
        papers.append(
            Paper(
                arxiv_id=arxiv_id,
                title=title,
                authors=authors,
                abstract=abstract,
                published=published.isoformat(),
                updated=updated_raw,
                categories=categories,
                topics=topics,
                score=score,
                url=f"https://arxiv.org/abs/{arxiv_id}",
            )
        )

    return sorted(
        papers,
        key=lambda paper: (
            -paper.score,
            -parse_datetime(paper.published).timestamp(),
            paper.title.lower(),
        ),
    )


def clean_text(value: str) -> str:
    return re.sub(r"\s+", " ", value).strip()


def api_query(now: datetime | None = None) -> str:
    now = now or datetime.now(timezone.utc)
    start = now - timedelta(days=LOOKBACK_DAYS)
    lower = start.strftime("%Y%m%d%H%M")
    upper = now.strftime("%Y%m%d%H%M")
    query = f"({CATEGORY_QUERY}) AND submittedDate:[{lower} TO {upper}]"
    return urllib.parse.urlencode(
        {
            "search_query": query,
            "start": 0,
            "max_results": MAX_RESULTS,
            "sortBy": "submittedDate",
            "sortOrder": "descending",
        }
    )


def fetch_recent(now: datetime | None = None) -> list[Paper]:
    request = urllib.request.Request(
        f"{API_URL}?{api_query(now)}",
        headers={"User-Agent": USER_AGENT, "Accept": "application/atom+xml"},
    )
    last_error: Exception | None = None
    for attempt in range(3):
        try:
            with urllib.request.urlopen(request, timeout=45) as response:
                return parse_feed(response.read(), now)
        except (urllib.error.URLError, TimeoutError, ET.ParseError) as error:
            last_error = error
            if attempt < 2:
                time.sleep(3 * (attempt + 1))
    raise RuntimeError(f"Could not fetch arXiv after three attempts: {last_error}")


def load_seen() -> dict[str, str]:
    path = REPORTS / "seen.json"
    if not path.exists():
        return {}
    return json.loads(path.read_text(encoding="utf-8"))


def load_existing_report(day: date) -> list[Paper] | None:
    path = REPORTS / f"{day.isoformat()}.json"
    if not path.exists():
        return None
    payload = json.loads(path.read_text(encoding="utf-8"))
    return [
        Paper(
            **{
                **item,
                "authors": tuple(item["authors"]),
                "categories": tuple(item["categories"]),
                "topics": tuple(item["topics"]),
            }
        )
        for item in payload["papers"]
    ]


def write_json(path: Path, data: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def markdown_report(day: date, papers: Iterable[Paper]) -> str:
    items = list(papers)
    lines = [
        f"# Robotics arXiv Daily Digest · {day.isoformat()}",
        "",
        f"**{len(items)} new robotics-relevant papers** · Source: arXiv · Dates in UTC",
        "",
        "This digest searches recent submissions in `cs.RO`, `eess.SY`, `cs.AI`, `cs.CV`, and `cs.LG`, then selects papers whose title or abstract matches robotics topics.",
        "",
    ]
    if not items:
        lines += ["No new matching papers were found in the latest search window.", ""]
    for number, paper in enumerate(items, 1):
        lines += [
            f"## {number}. {paper.title}",
            "",
            f"**Topics:** {', '.join(paper.topics)}<br/>",
            f"**Authors:** {', '.join(paper.authors[:8])}{' et al.' if len(paper.authors) > 8 else ''}<br/>",
            f"**Submitted:** {parse_datetime(paper.published).strftime('%Y-%m-%d %H:%M UTC')}<br/>",
            f"**arXiv:** [{paper.arxiv_id}]({paper.url})",
            "",
            paper.abstract,
            "",
        ]
    return "\n".join(lines)


def make_pdf(path: Path, day: date, papers: list[Paper]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    document = SimpleDocTemplate(
        str(path),
        pagesize=A4,
        rightMargin=18 * mm,
        leftMargin=18 * mm,
        topMargin=18 * mm,
        bottomMargin=17 * mm,
        title=f"Robotics arXiv Daily Digest - {day.isoformat()}",
        author="ws_arXiv",
    )
    navy = colors.HexColor("#172b4d")
    blue = colors.HexColor("#3867d6")
    pale = colors.HexColor("#eaf0ff")
    muted = colors.HexColor("#64748b")
    styles = getSampleStyleSheet()
    styles.add(ParagraphStyle(name="CoverTitle", parent=styles["Title"], fontName="Helvetica-Bold", fontSize=23, leading=28, textColor=navy, alignment=TA_LEFT, spaceAfter=7))
    styles.add(ParagraphStyle(name="CoverSub", parent=styles["Normal"], fontName="Helvetica", fontSize=10, leading=15, textColor=muted, spaceAfter=10))
    styles.add(ParagraphStyle(name="PaperTitle", parent=styles["Heading2"], fontName="Helvetica-Bold", fontSize=12, leading=16, textColor=navy, spaceBefore=1, spaceAfter=5, keepWithNext=True))
    styles.add(ParagraphStyle(name="Metadata", parent=styles["Normal"], fontSize=8.5, leading=12, textColor=muted, spaceAfter=5))
    styles.add(ParagraphStyle(name="AbstractText", parent=styles["BodyText"], fontSize=9, leading=13, textColor=colors.HexColor("#293449"), spaceAfter=7))
    styles.add(ParagraphStyle(name="EmptyNote", parent=styles["BodyText"], fontSize=11, leading=17, textColor=muted, backColor=pale, borderPadding=12, spaceBefore=8))

    story = [
        Paragraph("ROBOTICS RESEARCH · DAILY BRIEF", styles["CoverSub"]),
        Paragraph("New papers, clearly sorted.", styles["CoverTitle"]),
        Paragraph(f"{day.strftime('%A, %d %B %Y')} &nbsp;·&nbsp; {len(papers)} new matching papers &nbsp;·&nbsp; UTC", styles["CoverSub"]),
        HRFlowable(width="100%", thickness=1, color=blue, spaceBefore=2, spaceAfter=13),
        Paragraph("Scope: cs.RO, eess.SY, cs.AI, cs.CV and cs.LG, filtered for robotics-related topics.", styles["Metadata"]),
        Spacer(1, 7),
    ]
    if not papers:
        story.append(Paragraph("No new matching papers were found in the latest search window.", styles["EmptyNote"]))
    for number, paper in enumerate(papers, 1):
        title = escape_markup(paper.title)
        authors = ", ".join(paper.authors[:8]) + (" et al." if len(paper.authors) > 8 else "")
        submitted = parse_datetime(paper.published).strftime("%d %b %Y, %H:%M UTC")
        block = [
            Paragraph(f"{number:02d} &nbsp; {title}", styles["PaperTitle"]),
            Paragraph(
                f"<font color='{blue.hexval()}'>{escape_markup(' · '.join(paper.topics))}</font><br/>"
                f"{escape_markup(authors)}<br/>{submitted} &nbsp;·&nbsp; "
                f"<link href='{paper.url}' color='{blue.hexval()}'>{paper.arxiv_id}</link>",
                styles["Metadata"],
            ),
            Paragraph(escape_markup(paper.abstract), styles["AbstractText"]),
            HRFlowable(width="100%", thickness=0.45, color=colors.HexColor("#e1e7f0"), spaceBefore=2, spaceAfter=9),
        ]
        story.append(KeepTogether(block))

    def footer(canvas, doc):
        canvas.saveState()
        canvas.setStrokeColor(colors.HexColor("#dbe3ef"))
        canvas.line(18 * mm, 12 * mm, A4[0] - 18 * mm, 12 * mm)
        canvas.setFont("Helvetica", 8)
        canvas.setFillColor(muted)
        canvas.drawString(18 * mm, 7 * mm, "Built from public arXiv metadata · See linked abstracts for the source")
        canvas.drawRightString(A4[0] - 18 * mm, 7 * mm, f"{doc.page}")
        canvas.restoreState()

    document.build(story, onFirstPage=footer, onLaterPages=footer)


def escape_markup(value: str) -> str:
    return html.escape(value, quote=False).replace("\n", " ")


def html_page(day: date, items: list[dict[str, object]], title: str | None = None) -> str:
    heading = title or f"Robotics arXiv Digest · {day.isoformat()}"
    cards = []
    for index, paper in enumerate(items, 1):
        tags = "".join(f'<span class="tag">{html.escape(str(topic))}</span>' for topic in paper["topics"])
        authors = ", ".join(paper["authors"][:8])
        if len(paper["authors"]) > 8:
            authors += " et al."
        cards.append(
            '<article class="paper">'
            f'<div class="paper-no">{index:02d}</div><div class="paper-body">'
            f'<h2><a href="{html.escape(str(paper["url"]), quote=True)}">{html.escape(str(paper["title"]))}</a></h2>'
            f'<div class="tags">{tags}</div>'
            f'<p class="authors">{html.escape(authors)} · {parse_datetime(str(paper["published"])).strftime("%d %b %Y, %H:%M UTC")}</p>'
            f'<p class="abstract">{html.escape(str(paper["abstract"]))}</p>'
            f'<a class="arxiv-link" href="{html.escape(str(paper["url"]), quote=True)}">Read on arXiv ↗</a>'
            '</div></article>'
        )
    content = "".join(cards) if cards else '<div class="empty">No new matching papers were found in the latest search window.</div>'
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="A daily, topic-filtered digest of new robotics research on arXiv.">
<title>{html.escape(heading)}</title><style>
:root{{--ink:#172b4d;--muted:#63738c;--blue:#3867d6;--line:#e2e8f0;--paper:#fff;--wash:#f5f7fb}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--wash);color:var(--ink);font:16px/1.6 Inter,-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif}}
.wrap{{width:min(100% - 36px,920px);margin:0 auto}}header{{padding:50px 0 30px;background:linear-gradient(145deg,#132846,#244875);color:white}}
.eyebrow{{font-size:12px;font-weight:700;letter-spacing:.15em;text-transform:uppercase;color:#a9c5ff}}h1{{font-size:clamp(30px,6vw,48px);letter-spacing:-.04em;line-height:1.08;margin:12px 0}}.sub{{margin:0;color:#d5e1f2}}
.toolbar{{display:flex;gap:12px;flex-wrap:wrap;margin-top:24px}}.button{{display:inline-block;border:1px solid #7392c5;border-radius:8px;padding:10px 15px;color:#fff;text-decoration:none;font-size:14px;font-weight:650}}.button.primary{{background:#fff;color:#17345c;border-color:#fff}}
main{{padding:26px 0 70px}}.summary{{display:flex;align-items:center;justify-content:space-between;gap:16px;margin-bottom:18px}}.count{{font-size:14px;color:var(--muted)}}.count strong{{font-size:25px;color:var(--ink);margin-right:5px}}.paper{{display:grid;grid-template-columns:44px 1fr;gap:15px;background:var(--paper);border:1px solid var(--line);border-radius:12px;padding:21px 23px;margin:12px 0;box-shadow:0 4px 15px #152b4a08}}.paper-no{{display:grid;place-items:center;width:38px;height:38px;border-radius:10px;background:#eaf0ff;color:var(--blue);font-weight:750;font-variant-numeric:tabular-nums}}.paper h2{{font-size:18px;line-height:1.4;margin:0 0 10px;letter-spacing:-.015em}}a{{color:inherit}}.paper h2 a{{text-decoration:none}}.paper h2 a:hover,.arxiv-link:hover{{color:var(--blue)}}.tags{{display:flex;gap:6px;flex-wrap:wrap}}.tag{{padding:3px 9px;border-radius:999px;background:#edf3ff;color:#325b9e;font-size:11px;font-weight:650}}.authors{{font-size:12px;color:var(--muted);margin:9px 0}}.abstract{{font-size:14px;color:#45546b;margin:10px 0 11px}}.arxiv-link{{font-size:13px;font-weight:700;color:var(--blue);text-decoration:none}}.empty{{padding:24px;background:white;border:1px solid var(--line);border-radius:12px;color:var(--muted)}}footer{{padding:22px 0;border-top:1px solid var(--line);font-size:12px;color:var(--muted)}}footer a{{color:var(--blue)}}@media(max-width:560px){{header{{padding:35px 0 24px}}.paper{{padding:16px;grid-template-columns:32px 1fr;gap:11px}}.paper-no{{width:30px;height:30px;font-size:12px}}.summary{{align-items:flex-start}}}}
</style></head><body><header><div class="wrap"><div class="eyebrow">Open research · arXiv</div><h1>Robotics, in focus.</h1><p class="sub">A daily digest of new papers across robotics, embodied AI, control and autonomy.</p><div class="toolbar"><a class="button primary" href="reports/latest.pdf">Download today’s PDF ↗</a><a class="button" href="reports/latest.md">Markdown</a><a class="button" href="reports/archive/index.html">Browse archive</a></div></div></header>
<main class="wrap"><div class="summary"><div class="count"><strong>{len(items)}</strong>new matching papers</div><div class="count">{day.strftime('%A, %d %B %Y')} · UTC</div></div>{content}</main><footer><div class="wrap">Metadata from the public arXiv API · <a href="https://github.com/Liding-Zhang/ws_arXiv">Source and methodology</a> · Topic matches are automated; always read the original abstract.</div></footer></body></html>'''


def build_archive(site: Path) -> None:
    archive_files = sorted(REPORTS.glob("[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9].json"), reverse=True)
    rows = []
    for filename in archive_files:
        data = json.loads(filename.read_text(encoding="utf-8"))
        day = date.fromisoformat(str(data["date"]))
        rows.append(
            f'<a class="row" href="{day.isoformat()}.pdf"><span>{day.strftime("%d %b %Y")}</span>'
            f'<span>{len(data["papers"])} papers</span><span>PDF ↗</span></a>'
        )
    listing = "".join(rows) or '<p class="muted">The first digest will appear after the scheduled workflow runs.</p>'
    page = f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Digest archive · Robotics arXiv</title><style>
body{{margin:0;background:#f5f7fb;color:#172b4d;font:15px/1.6 Inter,-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif}}main{{width:min(100% - 36px,760px);margin:55px auto}}a{{color:inherit;text-decoration:none}}h1{{font-size:36px;letter-spacing:-.035em;margin-bottom:4px}}.muted{{color:#63738c}}.row{{display:grid;grid-template-columns:1fr 100px 60px;gap:14px;background:white;border:1px solid #e2e8f0;border-radius:9px;padding:14px 16px;margin:8px 0}}.row:hover{{border-color:#3867d6}}.row span:last-child{{color:#3867d6;font-weight:700;text-align:right}}@media(max-width:480px){{.row{{grid-template-columns:1fr 65px 38px;gap:7px;font-size:13px}}}}
</style></head><body><main><p><a class="muted" href="../index.html">← Robotics arXiv Digest</a></p><h1>Daily archive</h1><p class="muted">PDF reports generated from recent public arXiv submissions.</p>{listing}</main></body></html>'''
    (site / "reports" / "archive" / "index.html").write_text(page, encoding="utf-8")


def prune_dated_reports(directory: Path, suffixes: tuple[str, ...]) -> None:
    """Keep only the newest dated report files in the current working tree."""
    for suffix in suffixes:
        dated_files = sorted(
            directory.glob(f"[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]{suffix}"),
            reverse=True,
        )
        for path in dated_files[ARCHIVE_LIMIT:]:
            path.unlink()


def publish(papers: list[Paper], now: datetime | None = None) -> tuple[Path, Path, Path]:
    now = now or datetime.now(timezone.utc)
    day = now.date()
    today = day.isoformat()
    serializable = [asdict(paper) for paper in papers]
    payload = {"date": today, "generated_at": now.isoformat(), "source": API_URL, "papers": serializable}
    REPORTS.mkdir(parents=True, exist_ok=True)
    archive_json = REPORTS / f"{today}.json"
    archive_md = REPORTS / f"{today}.md"
    archive_pdf = REPORTS / f"{today}.pdf"
    DOCS.mkdir(parents=True, exist_ok=True)
    write_json(archive_json, payload)
    archive_md.write_text(markdown_report(day, papers), encoding="utf-8")
    make_pdf(archive_pdf, day, papers)
    write_json(REPORTS / "latest.json", payload)
    (REPORTS / "latest.md").write_text(markdown_report(day, papers), encoding="utf-8")
    make_pdf(REPORTS / "latest.pdf", day, papers)

    (DOCS / "index.html").write_text(html_page(day, serializable), encoding="utf-8")
    (DOCS / "reports" / "latest.md").parent.mkdir(parents=True, exist_ok=True)
    write_json(DOCS / "reports" / "latest.json", payload)
    (DOCS / "reports" / "latest.md").write_text(markdown_report(day, papers), encoding="utf-8")
    make_pdf(DOCS / "reports" / "latest.pdf", day, papers)
    archive_dir = DOCS / "reports" / "archive"
    archive_dir.mkdir(parents=True, exist_ok=True)
    make_pdf(archive_dir / f"{today}.pdf", day, papers)
    prune_dated_reports(REPORTS, (".json", ".md", ".pdf"))
    prune_dated_reports(archive_dir, (".pdf",))
    build_archive(DOCS)
    return archive_json, archive_md, archive_pdf


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--date", help="Use this UTC date for a reproducible local preview (YYYY-MM-DD)")
    parser.add_argument("--fixture", type=Path, help="Parse a saved arXiv Atom XML response instead of making a network request")
    args = parser.parse_args()
    now = datetime.combine(date.fromisoformat(args.date), datetime.min.time(), timezone.utc) + timedelta(hours=12) if args.date else datetime.now(timezone.utc)
    existing = load_existing_report(now.date())
    if existing is not None:
        print(f"Report for {now.date().isoformat()} already exists. Nothing to update.")
        return 0
    elif args.fixture:
        papers = parse_feed(args.fixture.read_bytes(), now)
    else:
        papers = fetch_recent(now)
    seen = load_seen()
    cutoff = (now - timedelta(days=90)).date().isoformat()
    seen = {paper_id: first_seen for paper_id, first_seen in seen.items() if first_seen >= cutoff}
    papers = [paper for paper in papers if paper.arxiv_id not in seen]
    for paper in papers:
        seen[paper.arxiv_id] = now.date().isoformat()
    paths = publish(papers, now)
    write_json(REPORTS / "seen.json", seen)
    print(f"Published {len(papers)} papers for {now.date().isoformat()}")
    for path in paths:
        print(path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
