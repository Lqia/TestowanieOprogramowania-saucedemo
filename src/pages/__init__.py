"""Obiekty stron dla aplikacji Sauce Demo."""

from pages.base_page import BasePage
from pages.cart_page import CartPage
from pages.checkout_page import (
    CheckoutCompletePage,
    CheckoutInfoPage,
    CheckoutOverviewPage,
)
from pages.components import Header
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage

__all__ = [
    "BasePage",
    "CartPage",
    "CheckoutCompletePage",
    "CheckoutInfoPage",
    "CheckoutOverviewPage",
    "Header",
    "InventoryPage",
    "LoginPage",
]
