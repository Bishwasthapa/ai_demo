# Project Notes

This project uses Python 3.12, FastAPI, SQLite, `pytest`, and `ruff`.

## Commands
- Single test: `pytest tests/test_pricing.py -q`
- Full tests: `pytest -q`
- Lint: `ruff check src/ tests/`

## Hard rules
1. Never read, print, or commit `.env`.
2. Never rewrite untouched functions; return minimal diffs.
3. Always run the relevant `pytest` target after editing code.
4. Use parameterized SQL queries only.
