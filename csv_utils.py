"""CSV Utilities - A simple library for CSV operations."""

import csv
import json
from typing import List, Dict, Any, Optional


def parse_csv(filepath: str, delimiter: str = ',') -> List[Dict[str, Any]]:
    """Parse a CSV file and return a list of dictionaries.
    
    Args:
        filepath: Path to the CSV file
        delimiter: Field delimiter (default: comma)
    
    Returns:
        List of dictionaries where keys are column headers
    """
    with open(filepath, 'r', newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f, delimiter=delimiter)
        return list(reader)


def parse_csv_string(content: str, delimiter: str = ',') -> List[Dict[str, Any]]:
    """Parse a CSV string and return a list of dictionaries.
    
    Args:
        content: CSV content as a string
        delimiter: Field delimiter (default: comma)
    
    Returns:
        List of dictionaries where keys are column headers
    """
    lines = content.strip().split('\n')
    if not lines:
        return []
    
    headers = lines[0].split(delimiter)
    result = []
    
    for line in lines[1:]:
        values = line.split(delimiter)
        row = dict(zip(headers, values))
        result.append(row)
    
    return result


def to_json(data: List[Dict[str, Any]], indent: Optional[int] = 2) -> str:
    """Convert CSV data to JSON string.
    
    Args:
        data: List of dictionaries (parsed CSV data)
        indent: JSON indentation (default: 2)
    
    Returns:
        JSON string representation
    """
    return json.dumps(data, indent=indent)


def write_csv(data: List[Dict[str, Any]], filepath: str, delimiter: str = ',') -> None:
    """Write data to a CSV file.
    
    Args:
        data: List of dictionaries to write
        filepath: Output file path
        delimiter: Field delimiter (default: comma)
    """
    if not data:
        return
    
    fieldnames = list(data[0].keys())
    
    with open(filepath, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames, delimiter=delimiter)
        writer.writeheader()
        writer.writerows(data)


if __name__ == '__main__':
    # Example usage
    sample_csv = """name,age,city
Alice,30,New York
Bob,25,Los Angeles
Charlie,35,Chicago"""
    
    data = parse_csv_string(sample_csv)
    print("Parsed data:", data)
    print("\nAs JSON:")
    print(to_json(data))
