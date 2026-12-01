# News Last 48h — Macro & FX Market Monitoring

**Python research project | RSS/Atom data collection · Central-bank news · FX analysis · Automated reporting**

## Overview

While researching foreign-exchange markets, I needed a consistent way to follow economic announcements, monetary-policy developments and market-moving news across different trading sessions.

I developed News Last 48h as a personal research workflow to **collect recent information, structure it, and produce macro/FX reports**. I used the project to support my own market-monitoring routine.

## Workflow

1. **Collect:** parallel RSS/Atom requests across market-news and central-bank sources, using a configurable publication-time window.
2. **Organize:** export article titles, sources, publication timestamps, URLs and summaries into JSON.
3. **Analyze:** experimental macro-topic classification, contextual indicator extraction and rule-based G10 currency scoring.
4. **Report:** AI-assisted macro/FX summaries organized by trading session, with document-export components.

~~~text
Market news + central-bank feeds
                 |
          RSS/Atom collector
                 |
       Time-filtered article JSON
                 |
      Macro classification / FX rules
                 |
        AI-assisted market brief
                 |
     Overnight / regional / global reports
~~~

The project began as a standalone research workflow. Some of its collection and reporting ideas were subsequently incorporated into the [Macro & Financial Markets Terminal](https://github.com/KenaelMartini/macro-financial-markets-terminal).

## Technical implementation

| Area | Implementation |
| --- | --- |
| Language | Python |
| Ingestion | requests, feedparser, ThreadPoolExecutor |
| Configuration | YAML feed lists and lookback window |
| Data | Timestamped JSON article records |
| Macro/FX | Topic rules, contextual metrics and heuristic G10 currency scoring |
| Reporting | LLM-assisted narratives; Markdown, DOCX and PDF utilities |

See [Architecture](docs/ARCHITECTURE.md) and [Research context](docs/PROJECT_CONTEXT.md) for implementation details.

## Run the standalone collector

Python 3.10+ recommended.

~~~bash
python -m venv .venv
# Activate the virtual environment on your system
python -m pip install -r requirements-collector.txt
python src/news48_dump.py --yaml configs/sources_minimal.yaml --hours 48 --outdir out
~~~

The collector writes `out/articles.json`. Its basic date parsing, filtering and JSON-export operations are covered by offline tests:

~~~bash
python -m unittest discover -s tests -v
~~~

The end-to-end report-generation modules require additional setup, including external model APIs and, for some PDF conversion paths, Microsoft Word on Windows. The standalone command above runs news collection only.

## Repository structure

| Location | Content |
| --- | --- |
| `src/news48_dump.py` | RSS/Atom news collector |
| `configs/` | News sources and experimental model settings |
| `ai_core/` | Macro classification, scoring and AI-report modules |
| `src/generators/`, `src/market_snapshot/`, `src/price_in/` | Experimental market-analysis components |
| `Formatter/` | Document-formatting utilities |
| `docs/` | Architecture and research context |
| `examples/` | Example report structure |

[View the report structure](examples/REPORT_STRUCTURE.md).

## Scope

This is a **personal FX research and automation project**, not an execution platform. Currency scores are exploratory heuristics and are not presented as statistically validated predictions. AI-assisted report content requires verification against its original sources; coverage and freshness depend on external feeds.

**Author:** Kénael Martini · Independent research project
