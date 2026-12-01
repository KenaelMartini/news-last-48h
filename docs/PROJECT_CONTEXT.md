# Research Context and Design Notes

## Motivation

News Last 48h originated from a practical problem in discretionary FX market research: monitoring monetary-policy decisions, macroeconomic releases and market-moving news across multiple sources and trading sessions required repeated manual collection.

The project explored a more systematic workflow for gathering recent information and preparing macro/FX research briefs. It was developed for personal use, not as a commercial platform or an automated trading system.

## Implementation

The experimental workflow contains several components:

- **Ingestion:** configurable RSS/Atom collection with a publication-time window and concurrent HTTP requests.
- **Data preparation:** article metadata, timestamps, summaries and links represented in structured JSON.
- **Macro processing:** topic classification, contextual number extraction and rule-based G10 FX scoring.
- **Reporting:** AI-assisted overnight, regional-session and global macro/FX commentary, with document export utilities.

The standalone RSS collector is documented in the repository README. The wider reporting workflow reflects the historical development environment and includes dependencies on external APIs, Windows-specific tools and machine-local paths.

## Research scope

The workflow was used to support personal FX market monitoring. The scoring layers are exploratory heuristics; the repository does not establish a statistically significant predictive edge or trading profitability.

Some reporting modules use a language model to draft and structure financial commentary. Their outputs require source checking and human review, especially for economic figures, market interpretations and directional assessments.

## Project evolution

Parts of the collection and reporting workflow were subsequently adapted into the [Macro & Financial Markets Terminal](https://github.com/KenaelMartini/macro-financial-markets-terminal). The two repositories represent successive stages of work rather than wholly independent systems.

## Potential improvements

- Separate ingestion, validation, scoring and report generation behind stable interfaces.
- Improve article deduplication, source provenance and time-zone handling.
- Increase automated test coverage using deterministic fixtures.
- Evaluate macro-classification accuracy and the predictive properties of currency scores independently.
- Replace legacy absolute paths and proprietary desktop dependencies with portable configuration.

These items describe possible future work, not features already delivered.
