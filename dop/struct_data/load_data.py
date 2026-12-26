import csv
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_PATH = os.path.join(BASE_DIR, "abiturients.csv")


def load(path=CSV_PATH):
    with open(path, newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))
