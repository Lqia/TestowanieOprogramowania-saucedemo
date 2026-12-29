"""Obiekt strony koszyka."""

from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from pages.checkout_page import CheckoutInfoPage
from pages.components import Header


class CartPage(BasePage):
    """Strona koszyka z lista produktow i przyciskiem zamowienia."""

    PATH = "cart.html"
    MARKER = (By.ID, "checkout")

    ITEM_CARDS = (By.CSS_SELECTOR, "[data-test='inventory-item']")
    ITEM_NAMES = (By.CSS_SELECTOR, "[data-test='inventory-item-name']")
    CARD_REMOVE_BUTTON = (By.CSS_SELECTOR, "button[id^='remove-']")
    CHECKOUT_BUTTON = (By.ID, "checkout")

    def __init__(self, driver, base_url):
        super().__init__(driver, base_url)
        self.header = Header(self.driver, self.wait, self.base_url)

    def item_names(self):
        """Zwraca nazwy produktow w koszyku."""
        return [el.text.strip() for el in self.find_all(self.ITEM_NAMES)]

    def remove_product(self, product_name):
        """Usuwa wybrany produkt z koszyka po nazwie."""
        for card in self.find_all(self.ITEM_CARDS):
            name = card.find_element(*self.ITEM_NAMES).text.strip()
            if name == product_name:
                card.find_element(*self.CARD_REMOVE_BUTTON).click()
                return self
        raise ValueError(f"Nie znaleziono produktu w koszyku: {product_name}")

    def go_to_checkout(self):
        """Przechodzi do formularza danych dostawy."""
        self.click(self.CHECKOUT_BUTTON)
        return CheckoutInfoPage(self.driver, self.base_url).wait_for_page()

    def try_checkout(self):
        """Klika Checkout bez czekania na kolejna strone i zwraca URL."""
        self.click(self.CHECKOUT_BUTTON)
        return self.current_url()
