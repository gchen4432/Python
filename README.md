# CSV Utils

A simple CSV utility library for parsing and manipulating CSV files.

## Features

- Parse CSV files and strings
- Convert CSV to JSON
- Write data to CSV format

## Usage

```python
from csv_utils import parse_csv, to_json, write_csv

# Parse a CSV file
data = parse_csv('data.csv')

# Convert to JSON
json_data = to_json(data)

# Write data to CSV
write_csv(data, 'output.csv')
```

## Installation

```bash
pip install -e .
```
