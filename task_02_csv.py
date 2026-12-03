import csv
import json


def convert_csv_to_json(filename):
    try:
        with open(filename, "r", encoding="utf-8", newline="") as csv_file:
            reader = csv.DictReader(csv_file)
            data = list(reader)

        with open("data.json", "w", encoding="utf-8") as json_file:
            json.dump(data, json_file)

        return True

    except (FileNotFoundError, PermissionError, csv.Error, OSError):
        return False
