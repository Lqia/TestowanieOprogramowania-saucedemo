"""Testy logowania i wylogowania - REQ-01."""

import pytest

from testdata.accounts import (
    STANDARD_USER,
    TOTAL_CATALOG_PRODUCTS,
    load_csv,
)

pytestmark = pytest.mark.regression


@pytest.mark.smoke
def test_successful_login(login_page):
    """TC-01: Poprawne logowanie kontem standard_user."""
    inventory = login_page.log_in(*STANDARD_USER)
    assert "inventory.html" in inventory.current_url()
    assert len(inventory.product_names()) == TOTAL_CATALOG_PRODUCTS


@pytest.mark.parametrize("case", load_csv("login_cases.csv"))
def test_failed_login(login_page, case):
    """TC-02..TC-07: Negatywne scenariusze logowania z pliku CSV."""
    page = login_page.log_in_expecting_failure(
        case["username"],
        case["password"],
    )
    assert page.error_message() == case["expected_error"]


def test_logout_returns_to_login_page(logged_in_inventory, base_url):
    """TC-08: Wylogowanie przez menu boczne wraca na strone logowania."""
    returned_login = logged_in_inventory.header.log_out()
    assert returned_login.current_url().rstrip("/") == base_url
