#!/usr/bin/env python3
"""Module for converting CSV data to a JSON file."""

import csv
import json


def convert_csv_to_json(csv_filename):
    """Convert a CSV file to data.json and return True if successful."""
    try:
        with open(csv_filename, "r", encoding="utf-8", newline="") as csv_f:
            rows = list(csv.DictReader(csv_f))
        with open("data.json", "w", encoding="utf-8") as json_f:
            json.dump(rows, json_f, indent=4)
        return True
    except Exception:
        return False
