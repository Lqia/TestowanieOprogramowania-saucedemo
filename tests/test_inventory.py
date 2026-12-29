"""Testy katalogu produktow i sortowania - REQ-02."""

import pytest

from testdata.accounts import (
    CHEAPEST_PRICE,
    MOST_EXPENSIVE_PRICE,
    TOTAL_CATALOG_PRODUCTS,
)

pytestmark = pytest.mark.regression


@pytest.mark.smoke
def test_default_catalog_sorted_a_to_z(logged_in_inventory):
    """TC-09: Domyslny katalog ma 6 produktow posortowanych A-Z."""
    names = logged_in_inventory.product_names()
    assert len(names) == TOTAL_CATALOG_PRODUCTS
    assert names == sorted(names)


def test_sort_by_name_z_to_a(logged_in_inventory):
    """TC-10: Sortowanie nazw produktow malejaco Z-A."""
    logged_in_inventory.sort_by("za")
    names = logged_in_inventory.product_names()
    assert len(names) == TOTAL_CATALOG_PRODUCTS
    assert names == sorted(names, reverse=True)


def test_sort_by_price_low_to_high(logged_in_inventory):
    """TC-11: Sortowanie cen produktow rosnaco."""
    logged_in_inventory.sort_by("lohi")
    prices = logged_in_inventory.product_prices()
    assert prices == sorted(prices)
    assert prices[0] == CHEAPEST_PRICE


def test_sort_by_price_high_to_low(logged_in_inventory):
    """TC-12: Sortowanie cen produktow malejaco."""
    logged_in_inventory.sort_by("hilo")
    prices = logged_in_inventory.product_prices()
    assert prices == sorted(prices, reverse=True)
    assert prices[0] == MOST_EXPENSIVE_PRICE
