"""Fixture'y i haki pytest dla testow Sauce Demo."""

import os
from pathlib import Path

import pytest
from pytest_html import extras as html_extras
from selenium.common.exceptions import WebDriverException

from browser import BROWSERS, create_browser
from config import BASE_URL
from pages import LoginPage
from testdata.accounts import STANDARD_USER

SCREENSHOTS_DIR = Path(__file__).resolve().parent.parent / "screenshots"


def _is_headless(config):
    """Sprawdza tryb bez okna z flagi --headless albo HEADLESS=1."""
    return config.getoption("--headless") or os.getenv("HEADLESS") == "1"


def pytest_addoption(parser):
    """Dodaje opcje wiersza polecen dla pytest."""
    parser.addoption(
        "--browser",
        default="firefox",
        choices=sorted(BROWSERS),
        help="Przegladarka: firefox, chrome lub edge",
    )
    parser.addoption(
        "--headless",
        action="store_true",
        help="Uruchom przegladarke bez okna",
    )
    parser.addoption(
        "--base-url",
        default=BASE_URL,
        help="Adres URL aplikacji Sauce Demo",
    )


def pytest_report_header(config):
    """Dopisuje konfiguracje uruchomienia do naglowka pytest."""
    url = config.getoption("--base-url").rstrip("/")
    browser = config.getoption("--browser")
    headless = _is_headless(config)
    return f"Sauce Demo: {url} | browser: {browser} | headless: {headless}"


@pytest.fixture(scope="session")
def base_url(request):
    """Zwraca adres URL testowanej aplikacji na cala sesje."""
    return request.config.getoption("--base-url").rstrip("/")


@pytest.fixture(scope="session")
def new_browser(request):
    """Zwraca funkcje tworzaca wybrana przegladarke."""
    name = request.config.getoption("--browser")
    without_window = _is_headless(request.config)
    return lambda: create_browser(name, without_window)


@pytest.fixture
def driver(new_browser):
    """Otwiera czysta przegladarke dla testu i zamyka ja po nim."""
    drv = new_browser()
    yield drv
    drv.quit()


@pytest.fixture
def login_page(driver, base_url):
    """Otwiera strone logowania gotowa do testu."""
    return LoginPage(driver, base_url).open()


@pytest.fixture
def logged_in_inventory(login_page):
    """Loguje standard_user i zwraca strone katalogu."""
    return login_page.log_in(*STANDARD_USER)


def _safe_filename(nodeid):
    """Zamienia nodeid testu na bezpieczna nazwe pliku PNG."""
    chars = [c if c.isalnum() or c in "-_" else "_" for c in nodeid]
    return "".join(chars) + ".png"


@pytest.hookimpl(wrapper=True)
def pytest_runtest_makereport(item, call):
    """Po porazce testu zapisuje zrzut ekranu i dokleja go do raportu."""
    report = yield
    if report.when == "call" and report.failed:
        drv = item.funcargs.get("driver")
        if drv is not None:
            try:
                SCREENSHOTS_DIR.mkdir(parents=True, exist_ok=True)
                filepath = SCREENSHOTS_DIR / _safe_filename(item.nodeid)
                drv.save_screenshot(str(filepath))

                png_base64 = drv.get_screenshot_as_base64()
                extras = getattr(report, "extras", [])
                extras.append(html_extras.png(png_base64, "Screenshot"))
                report.extras = extras
            except WebDriverException:
                pass
    return report
