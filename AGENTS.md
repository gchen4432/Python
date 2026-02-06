# AGENTS.md

This file provides guidance to WARP (warp.dev) when working with code in this repository.

## Project Overview

A Python library for CSV parsing, manipulation, and conversion. Single-module design using Python's built-in `csv` and `json` modules.

## Commands

```bash
# Install in development mode
pip install -e .

# Run the module directly (demo)
python csv_utils.py

# Run tests (when added)
python -m pytest
```

## Architecture

All functionality lives in `csv_utils.py` as standalone functions:
- `parse_csv()` - File-based CSV parsing using `csv.DictReader`
- `parse_csv_string()` - String-based CSV parsing (manual implementation)
- `to_json()` - Convert parsed data to JSON string
- `write_csv()` - Write list of dicts to CSV file using `csv.DictWriter`

Data flows as `List[Dict[str, Any]]` between all functions.
