#!/usr/bin/env python3
"""Convert CSV data to JSON format."""

import csv
import json


def convert_csv_to_json(csv_filename):
    """Read CSV rows as dicts and write JSON to data.json."""
    try:
        with open(csv_filename, "r", encoding="utf-8", newline="") as csv_f:
            rows = list(csv.DictReader(csv_f))
        with open("data.json", "w", encoding="utf-8") as json_f:
            json.dump(rows, json_f, indent=4)
        return True
    except Exception:
        return False
