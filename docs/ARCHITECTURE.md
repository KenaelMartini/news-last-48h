# Architecture

## System overview

The research workflow consists of a configurable article collector, optional macro-analysis modules and experimental report generators.

~~~text
RSS/Atom sources
      |
      v
src/news48_dump.py
 - parallel HTTP requests
 - publication-date filtering
 - normalization and JSON export
      |
      v
out/articles.json
      |
      +----> ai_core/ and src/generators/
                 |
           macro topic rules / FX scoring
                 |
           optional LLM report generation
                 |
            DOCX / PDF formatting
~~~

## Modules

| Component | Paths | Function |
| --- | --- | --- |
| Feed configuration | `configs/sources.yaml`, `configs/sources_minimal.yaml` | RSS/Atom source lists |
| Ingestion | `src/news48_dump.py` | Parse feeds, filter by time, export structured JSON |
| Classification and scoring | `ai_core/intelligence/`, `src/ai/`, `src/generators/` | Contextual data extraction and experimental FX rules |
| AI-assisted analysis | `ai_core/ai_analysis.py`, `ai_core/ai_*_core/` | Produce macro/FX report narratives |
| Output | `Formatter/`, `src/generate_desk_report.py` | Format and export documents |

## Data format

The standalone collector writes a JSON object with an `articles` array. Each article includes:

- `title`
- `url`
- `source`
- `published_utc`
- `summary`

See [README](../README.md) for the collector's installation and command-line arguments.

## Environment and dependencies

The collector can be tested independently with `requirements-collector.txt`. It accepts `--yaml`, `--hours`, `--outdir` and `--max-workers`.

The other components reflect the original research environment. They may require external data, model API credentials, Microsoft Word automation on Windows and adaptation of hard-coded file paths. They are retained for technical reference and are not packaged as a portable end-to-end application.

## Data quality and methodology

- Article timestamps and source URLs depend on feed metadata.
- Duplicate or syndicated articles may need additional identity checks.
- Macro classification and FX scoring use experimental rules and are not statistically calibrated.
- LLM commentary is draft research text and requires independent verification of facts and numerical claims.
- The project does not establish a trading strategy's profitability.
