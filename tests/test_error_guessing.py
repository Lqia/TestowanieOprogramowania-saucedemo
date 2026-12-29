"""Testy oparte na zgadywaniu bledow - REQ-05."""

import pytest

from pages import InventoryPage
from testdata.accounts import PROBLEM_USER

pytestmark = [pytest.mark.regression, pytest.mark.error_guessing]


def test_unauthenticated_access_to_inventory_is_blocked(driver, base_url):
    """TC-22: Wejscie na katalog bez logowania przekierowuje na login."""
    inventory = InventoryPage(driver, base_url)
    login_page = inventory.open_direct_expecting_redirect()
    expected = (
        "Epic sadface: You can only access '/inventory.html' "
        "when you are logged in."
    )
    assert login_page.error_message() == expected


@pytest.mark.xfail(
    reason="DEF-01: aplikacja pozwala przejsc do zamowienia z pustym koszykiem"
)
def test_empty_cart_checkout_should_be_blocked(logged_in_inventory):
    """TC-23: Pusty koszyk nie powinien wpuszczac do zamowienia - DEF-01."""
    cart = logged_in_inventory.header.open_cart()
    assert cart.item_names() == []
    url_after_click = cart.try_checkout()
    assert "cart.html" in url_after_click


@pytest.mark.xfail(
    reason="DEF-02: konto problem_user ignoruje sortowanie katalogu na Z-A"
)
def test_problem_user_sort_z_to_a(login_page):
    """TC-24: Konto problem_user powinno sortowac katalog Z-A - DEF-02."""
    inventory = login_page.log_in(*PROBLEM_USER)
    inventory.sort_by("za")
    names = inventory.product_names()
    assert names == sorted(names, reverse=True)
