from __future__ import annotations

import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path
from unittest.mock import patch

import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import arxiv_digest


ATOM_FIXTURE = b'''<?xml version="1.0" encoding="UTF-8"?>
<feed xmlns="http://www.w3.org/2005/Atom" xmlns:arxiv="http://arxiv.org/schemas/atom">
  <entry>
    <id>https://arxiv.org/abs/2612.12345v1</id>
    <published>2026-12-28T08:00:00Z</published>
    <updated>2026-12-28T08:00:00Z</updated>
    <title>  Tactile Robot Manipulation with a New Policy  </title>
    <summary>We study dexterous manipulation for a robot using tactile feedback and a learned policy.</summary>
    <author><name>Ada Lovelace</name></author>
    <author><name>Grace Hopper</name></author>
    <category term="cs.RO"/>
  </entry>
  <entry>
    <id>https://arxiv.org/abs/2612.54321v1</id>
    <published>2026-12-20T08:00:00Z</published>
    <updated>2026-12-20T08:00:00Z</updated>
    <title>An old robot manipulation paper</title>
    <summary>This paper is outside the selected time window.</summary>
    <author><name>Old Author</name></author>
    <category term="cs.RO"/>
  </entry>
  <entry>
    <id>https://arxiv.org/abs/2612.77777v1</id>
    <published>2026-12-28T10:00:00Z</published>
    <updated>2026-12-28T10:00:00Z</updated>
    <title>A general language model benchmark</title>
    <summary>No robotics topic appears in this abstract.</summary>
    <author><name>Test Author</name></author>
    <category term="cs.AI"/>
  </entry>
</feed>'''


class ParseFeedTests(unittest.TestCase):
    def test_filters_old_and_unrelated_entries(self) -> None:
        now = datetime(2026, 12, 29, 12, tzinfo=timezone.utc)
        papers = arxiv_digest.parse_feed(ATOM_FIXTURE, now)

        self.assertEqual([paper.arxiv_id for paper in papers], ["2612.12345"])
        self.assertIn("Manipulation & Grasping", papers[0].topics)
        self.assertEqual(papers[0].authors, ("Ada Lovelace", "Grace Hopper"))

    def test_deduplicates_versions(self) -> None:
        now = datetime(2026, 12, 29, 12, tzinfo=timezone.utc)
        duplicate = ATOM_FIXTURE.replace(
            b"</feed>",
            b'''<entry>
    <id>https://arxiv.org/abs/2612.12345v2</id>
    <published>2026-12-28T08:00:00Z</published>
    <updated>2026-12-29T08:00:00Z</updated>
    <title>Tactile Robot Manipulation revised</title>
    <summary>Updated version.</summary>
    <author><name>Ada Lovelace</name></author>
    <category term="cs.RO"/>
  </entry></feed>''',
        )

        papers = arxiv_digest.parse_feed(duplicate, now)
        self.assertEqual(sum(paper.arxiv_id == "2612.12345" for paper in papers), 1)

    def test_query_uses_utc_date_window_and_recent_first(self) -> None:
        now = datetime(2026, 12, 29, 12, tzinfo=timezone.utc)
        query = arxiv_digest.api_query(now)
        self.assertIn("submittedDate", query)
        self.assertIn("sortOrder=descending", query)


class ReportOutputTests(unittest.TestCase):
    def test_dated_archive_retains_only_ten_reports(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            directory = Path(temporary)
            for day in range(1, 13):
                (directory / f"2026-12-{day:02d}.pdf").write_bytes(b"pdf")

            arxiv_digest.prune_dated_reports(directory, (".pdf",))

            remaining = sorted(path.name for path in directory.glob("*.pdf"))
            self.assertEqual(len(remaining), 10)
            self.assertEqual(remaining[0], "2026-12-03.pdf")
            self.assertEqual(remaining[-1], "2026-12-12.pdf")

    def test_publish_creates_markdown_json_pdf_and_html(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            reports = root / "reports"
            docs = root / "docs"
            with patch.object(arxiv_digest, "REPORTS", reports), patch.object(arxiv_digest, "DOCS", docs):
                now = datetime(2026, 12, 29, 12, tzinfo=timezone.utc)
                papers = arxiv_digest.parse_feed(ATOM_FIXTURE, now)
                arxiv_digest.publish(papers, now)

                self.assertTrue((reports / "2026-12-29.pdf").read_bytes().startswith(b"%PDF"))
                self.assertTrue((reports / "latest.md").exists())
                self.assertTrue((docs / "index.html").exists())
                self.assertTrue((docs / "reports" / "archive" / "index.html").exists())

    def test_seen_papers_are_not_repeated_on_the_next_day(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            reports = root / "reports"
            docs = root / "docs"
            first_day = ["arxiv_digest.py", "--fixture", str(root / "fixture.xml"), "--date", "2026-12-29"]
            second_day = ["arxiv_digest.py", "--fixture", str(root / "fixture.xml"), "--date", "2026-12-30"]
            (root / "fixture.xml").write_bytes(ATOM_FIXTURE)
            with patch.object(arxiv_digest, "REPORTS", reports), patch.object(arxiv_digest, "DOCS", docs):
                with patch.object(sys, "argv", first_day):
                    arxiv_digest.main()
                with patch.object(sys, "argv", second_day):
                    arxiv_digest.main()

                second_report = arxiv_digest.json.loads((reports / "2026-12-30.json").read_text())
                self.assertEqual(second_report["papers"], [])


if __name__ == "__main__":
    unittest.main()
