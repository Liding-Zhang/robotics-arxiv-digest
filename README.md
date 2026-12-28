<div align="center">

<img src="assets/robotics-arxiv-digest.svg" alt="Robotics arXiv Digest logo" width="112" height="112">

# Robotics arXiv Digest

### A daily reading list for robotics research.

New papers across robotics, embodied AI, manipulation, planning, perception, autonomy, and control — selected from arXiv and published as a clean web page, Markdown report, and PDF.

[![Daily digest](https://github.com/Liding-Zhang/robotics-arxiv-digest/actions/workflows/daily-digest.yml/badge.svg)](https://github.com/Liding-Zhang/robotics-arxiv-digest/actions/workflows/daily-digest.yml)
[![Python 3.12](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Source: arXiv](https://img.shields.io/badge/source-arXiv-B31B1B?logo=arxiv&logoColor=white)](https://arxiv.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-315b83.svg)](LICENSE)

**[Download the latest PDF](https://github.com/Liding-Zhang/robotics-arxiv-digest/raw/main/reports/latest.pdf)** · **[Browse the archive](https://github.com/Liding-Zhang/robotics-arxiv-digest/tree/main/reports)** · **[Open the web edition](https://github.com/Liding-Zhang/robotics-arxiv-digest/blob/main/docs/index.html)**

</div>

---

## Today’s digest

The scheduled workflow refreshes the report once a day. The repository keeps the latest ten dated editions, plus the current `latest` files.

| Edition | Download |
| --- | --- |
| PDF | [Download `latest.pdf`](https://github.com/Liding-Zhang/robotics-arxiv-digest/raw/main/reports/latest.pdf) |
| Markdown | [Read `latest.md`](reports/latest.md) |
| Structured data | [Open `latest.json`](reports/latest.json) |
| Web page | [Open `docs/index.html`](docs/index.html) |

## What it tracks

The collector searches recent submissions in `cs.RO`, `eess.SY`, `cs.AI`, `cs.CV`, and `cs.LG`, then matches titles and abstracts against transparent robotics topic rules.

- Manipulation, grasping, dexterous and tactile robotics
- Motion planning and robot control
- Robot perception, localization and SLAM
- Navigation, autonomy and mobile robots
- Robot learning and embodied AI
- Multi-robot systems and collaboration
- Humanoid, legged and soft robotics

The labels help with discovery. Open the linked arXiv abstract before using a paper in research or a report.

## Daily automation

GitHub Actions runs every day at **06:17 UTC**. It looks back four days to tolerate delayed runs, uses arXiv IDs to avoid repeating a submission, generates the reports, and commits the result to `main` as `github-actions[bot]`. The visible dated archive keeps ten editions. Git itself retains files referenced by earlier commits.

The workflow can also be started manually from **Actions → Publish robotics arXiv digest → Run workflow**. Your computer does not need to be online.

## Run locally

```bash
git clone https://github.com/Liding-Zhang/robotics-arxiv-digest.git
cd robotics-arxiv-digest
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python src/arxiv_digest.py
```

Generated files appear in `reports/` and `docs/`. To use a saved Atom response without making a network request:

```bash
python src/arxiv_digest.py --fixture path/to/arxiv-response.xml --date 2026-12-29
```

Run the test suite with:

```bash
python -m unittest discover -s tests -v
```

## Data and attribution

Paper titles, abstracts, authors, dates, categories, and links come from arXiv’s public API. The report links to the original paper and does not redistribute paper PDFs. Reports are generated automatically, and workflow commits are attributed to `github-actions[bot]`.

## Contribute

Open an issue with an arXiv ID or submit a pull request with a focused change and a regression test where appropriate.

## License

The source code is available under the [MIT License](LICENSE). arXiv records remain attributed to their authors and arXiv.
