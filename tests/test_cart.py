"""Testy koszyka zakupowego - REQ-03."""

import pytest

from testdata.accounts import BACKPACK, BIKE_LIGHT, TOTAL_CATALOG_PRODUCTS

pytestmark = pytest.mark.regression


def test_empty_cart_boundary_zero_items(logged_in_inventory):
    """TC-13: Pusty koszyk ma 0 produktow i brak licznika."""
    assert logged_in_inventory.header.cart_count() == 0
    cart = logged_in_inventory.header.open_cart()
    assert cart.item_names() == []


@pytest.mark.smoke
def test_add_single_product_boundary_one_item(logged_in_inventory):
    """TC-14: Dodanie jednego produktu aktualizuje licznik i koszyk."""
    logged_in_inventory.add_product(BACKPACK)
    assert logged_in_inventory.header.cart_count() == 1

    cart = logged_in_inventory.header.open_cart()
    assert cart.item_names() == [BACKPACK]


def test_add_all_products_boundary_max_items(logged_in_inventory):
    """TC-15: Dodanie wszystkich 6 produktow z katalogu."""
    logged_in_inventory.add_all_products()
    assert logged_in_inventory.header.cart_count() == TOTAL_CATALOG_PRODUCTS

    cart = logged_in_inventory.header.open_cart()
    assert len(cart.item_names()) == TOTAL_CATALOG_PRODUCTS


def test_remove_products_updates_cart_state(logged_in_inventory):
    """TC-16: Usuwanie produktow zmienia stan koszyka 2 -> 1 -> 0."""
    logged_in_inventory.add_product(BACKPACK)
    logged_in_inventory.add_product(BIKE_LIGHT)
    assert logged_in_inventory.header.cart_count() == 2

    cart = logged_in_inventory.header.open_cart()
    cart.remove_product(BACKPACK)
    assert cart.item_names() == [BIKE_LIGHT]
    assert cart.header.cart_count() == 1

    cart.remove_product(BIKE_LIGHT)
    assert cart.item_names() == []
    assert cart.header.cart_count() == 0
