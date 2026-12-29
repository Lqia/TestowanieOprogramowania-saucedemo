"""Ustawienia projektu testowego Sauce Demo."""

import os

BASE_URL = os.getenv("SAUCEDEMO_URL", "https://www.saucedemo.com")
TIMEOUT = 10
WINDOW_SIZE = (1280, 900)
