"""Konta testowe, stale produktowe i odczyt plikow CSV."""

import csv
from pathlib import Path

import pytest

DATA_DIR = Path(__file__).parent

# Publiczne konta testowe z Sauce Demo
STANDARD_USER = ("standard_user", "secret_sauce")
PROBLEM_USER = ("problem_user", "secret_sauce")

# Nazwy i ceny produktow uzywane w testach
BACKPACK = "Sauce Labs Backpack"
BIKE_LIGHT = "Sauce Labs Bike Light"

TOTAL_CATALOG_PRODUCTS = 6
CHEAPEST_PRICE = 7.99
MOST_EXPENSIVE_PRICE = 49.99


def load_csv(filename):
    """Wczytuje wiersze z CSV jako liste pytest.param z id z kolumny id."""
    path = DATA_DIR / filename
    with open(path, encoding="utf-8", newline="") as file:
        rows = list(csv.DictReader(file, delimiter=";"))
    return [pytest.param(row, id=row["id"]) for row in rows]
