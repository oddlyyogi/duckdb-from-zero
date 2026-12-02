# DuckDB from Zero: shopduck

[![ci](https://github.com/oddlyyogi/duckdb-from-zero/actions/workflows/ci.yml/badge.svg)](https://github.com/oddlyyogi/duckdb-from-zero/actions/workflows/ci.yml)

The code for the **DuckDB** video course. One project, **shopduck**, grows chapter by chapter: the data of a small
online shop that sells duck-themed products. It starts with a CSV export queried in place, then adds a real database
file, messy imports, Parquet and partitions, analysis SQL, nested data and VARIANT, Python, safe changes,
performance work, other databases and MotherDuck, a DuckLake lakehouse, search and spatial, and finally tests and CI.

The root of this repository is the latest finished project. Each chapter's finished project is in [`chapters/`](chapters).
Generated data (`data/raw/`, `data/bench/`), exported files (`lake/`) and database files are not committed; the
generator recreates the same data every time from fixed seeds.

| # | Chapter | Folder |
|---|---------|--------|
| 1 | Query a CSV Without Importing It, Then Keep the Data | [chapters/01-query-a-csv-then-keep-the-data](chapters/01-query-a-csv-then-keep-the-data) |
| 2 | Load Messy CSV, JSON and Excel Exports | [chapters/02-load-messy-csv-json-and-excel](chapters/02-load-messy-csv-json-and-excel) |
| 3 | Stop Shipping CSVs: Parquet and Partitions | [chapters/03-parquet-and-partitions](chapters/03-parquet-and-partitions) |
| 4 | Write Analysis SQL Faster, Plus Windows and Time Series | [chapters/04-analysis-sql-windows-and-time-series](chapters/04-analysis-sql-windows-and-time-series) |
| 5 | Nested and Semi-Structured Data: JSON, Lists, Structs and VARIANT | [chapters/05-nested-data-json-lists-structs-variant](chapters/05-nested-data-json-lists-structs-variant) |
| 6 | DuckDB Inside Python, and Changing Data Safely | [chapters/06-duckdb-in-python-and-changing-data](chapters/06-duckdb-in-python-and-changing-data) |
| 7 | Why Is This Query Slow? Performance in DuckDB | [chapters/07-why-is-this-query-slow](chapters/07-why-is-this-query-slow) |
| 8 | Talk to Other Databases, Plus MotherDuck in the Cloud | [chapters/08-other-databases-and-motherduck](chapters/08-other-databases-and-motherduck) |
| 9 | A Local Lakehouse with DuckLake, Plus Search and Spatial | [chapters/09-ducklake-search-and-spatial](chapters/09-ducklake-search-and-spatial) |
| 10 | Ship It: Tests, CI and Good Practices | [chapters/10-tests-ci-and-good-practices](chapters/10-tests-ci-and-good-practices) |

## Build it

```bash
python3.12 -m venv .venv && . .venv/bin/activate && pip install -r requirements.txt
python generator/generate.py --events   # writes data/raw/
python build.py                          # builds shopduck.duckdb and exports lake/
pip install -r requirements-dev.txt && python -m pytest -q   # the tests
duckdb shopduck.duckdb                   # the DuckDB CLI, for the SQL in the chapters
```

The same steps run in GitHub Actions on every push (`.github/workflows/ci.yml`).

## Versions

DuckDB 2.0.1 (CLI and the `duckdb` Python package), Python 3.12.

## License

MIT
