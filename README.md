<div align="center">

# ws_arXiv

### A daily, topic-filtered digest of robotics research on arXiv.

New papers across robotics, embodied AI, manipulation, planning, perception, autonomy, and control — collected in one readable report.

[![Daily digest](https://github.com/Liding-Zhang/ws_arXiv/actions/workflows/daily-digest.yml/badge.svg)](https://github.com/Liding-Zhang/ws_arXiv/actions/workflows/daily-digest.yml)
[![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![arXiv](https://img.shields.io/badge/source-arXiv-B31B1B?logo=arxiv&logoColor=white)](https://arxiv.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-315b83.svg)](LICENSE)

**[📄 Download the latest PDF](reports/latest.pdf)** · **[🗂 Browse dated reports](reports/)** · **[🌐 Read the web edition](docs/index.html)**

</div>

---

## Today’s digest

The scheduled workflow refreshes these links each day. The repository keeps the latest ten dated Markdown, JSON, and PDF editions in [`reports/`](reports/), plus the current `latest` files.

| Edition | Link |
| --- | --- |
| PDF | [reports/latest.pdf](reports/latest.pdf) |
| Markdown | [reports/latest.md](reports/latest.md) |
| Structured data | [reports/latest.json](reports/latest.json) |
| Web page | [docs/index.html](docs/index.html) |

## What it tracks

The collector checks recent submissions in these arXiv categories:

`cs.RO` · `eess.SY` · `cs.AI` · `cs.CV` · `cs.LG`

It then matches paper titles and abstracts against robotics topics, including:

- Manipulation, grasping, dexterous and tactile robotics
- Motion planning and robot control
- Robot perception, localization and SLAM
- Navigation, autonomy and mobile robots
- Robot learning and embodied AI
- Multi-robot systems and collaboration
- Humanoid, legged and soft robotics

Topic labels are generated from transparent keyword rules. They are a discovery aid, so check the linked arXiv abstract when deciding whether a paper is relevant.

## How the daily update works

GitHub Actions runs every day at **06:17 UTC**. It queries the public arXiv Atom API, looks back four days to tolerate delayed runs, and uses a committed arXiv-ID index to avoid listing the same submission twice. A dated report and the `latest` files are then regenerated and committed to `main` by `github-actions[bot]`. The visible dated archive keeps ten editions. Git itself retains files referenced by earlier commits.

The workflow can also be started manually from **Actions → Publish robotics arXiv digest → Run workflow**. Your computer does not need to be online.

## Run it locally

```bash
git clone https://github.com/Liding-Zhang/ws_arXiv.git
cd ws_arXiv
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python src/arxiv_digest.py
```

Generated files appear in `reports/` and `docs/`. To preview a saved Atom response without making a request:

```bash
python src/arxiv_digest.py --fixture path/to/arxiv-response.xml --date 2026-12-29
```

Run the test suite with:

```bash
python -m unittest discover -s tests -v
```

## Data and attribution

Paper titles, abstracts, authors, dates, categories, and arXiv links come from arXiv’s public API. The report links to the original paper and does not redistribute paper PDFs. Reports are generated automatically, and the workflow commits are attributed to `github-actions[bot]`.

## Contribute

Bug reports and improvements are welcome. Open an issue with the arXiv ID and explain what should change, or submit a pull request with a test for the new behavior.

## License

The source code is available under the [MIT License](LICENSE). arXiv records remain attributed to their authors and arXiv.
