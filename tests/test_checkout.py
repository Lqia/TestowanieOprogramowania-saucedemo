"""Testy procesu zamowienia i walidacji formularza - REQ-04."""

import pytest

from testdata.accounts import BACKPACK, BIKE_LIGHT, load_csv

pytestmark = pytest.mark.regression


@pytest.mark.smoke
def test_complete_checkout_e2e(logged_in_inventory):
    """TC-17: Pelny zakup 2 produktow i sprawdzenie kwot."""
    logged_in_inventory.add_product(BACKPACK)
    logged_in_inventory.add_product(BIKE_LIGHT)

    overview = (
        logged_in_inventory.header.open_cart()
        .go_to_checkout()
        .submit_info("Jan", "Kowalski", "00-001")
    )
    assert overview.item_total() == pytest.approx(39.98)
    assert overview.tax() == pytest.approx(3.20)
    assert overview.total() == pytest.approx(43.18)

    complete = overview.finish()
    assert complete.confirmation_header() == "Thank you for your order!"


def test_checkout_boundary_single_character_fields(logged_in_inventory):
    """TC-18: Minimalna dlugosc 1 znaku w polach formularza dostawy."""
    logged_in_inventory.add_product(BACKPACK)
    overview = (
        logged_in_inventory.header.open_cart()
        .go_to_checkout()
        .submit_info("A", "B", "1")
    )
    assert overview.item_total() == pytest.approx(29.99)


@pytest.mark.parametrize("case", load_csv("checkout_cases.csv"))
def test_checkout_validation_errors(logged_in_inventory, case):
    """TC-19..TC-21: Walidacja pustych pol formularza z pliku CSV."""
    logged_in_inventory.add_product(BACKPACK)
    checkout_info = (
        logged_in_inventory.header.open_cart()
        .go_to_checkout()
        .submit_info_expecting_error(
            case["first_name"],
            case["last_name"],
            case["postal_code"],
        )
    )
    assert checkout_info.error_message() == case["expected_error"]
