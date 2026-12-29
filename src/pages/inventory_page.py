"""Obiekt strony katalogu produktow."""

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

from pages.base_page import BasePage
from pages.components import Header


class InventoryPage(BasePage):
    """Katalog produktow z sortowaniem i dodawaniem do koszyka."""

    PATH = "inventory.html"
    MARKER = (By.ID, "inventory_container")

    SORT_SELECT = (By.CSS_SELECTOR, "[data-test='product-sort-container']")
    ITEM_CARDS = (By.CSS_SELECTOR, "[data-test='inventory-item']")
    ITEM_NAMES = (By.CSS_SELECTOR, "[data-test='inventory-item-name']")
    ITEM_PRICES = (By.CSS_SELECTOR, "[data-test='inventory-item-price']")
    ADD_BUTTON = (By.CSS_SELECTOR, "button[id^='add-to-cart-']")

    def __init__(self, driver, base_url):
        super().__init__(driver, base_url)
        self.header = Header(self.driver, self.wait, self.base_url)

    def product_names(self):
        """Zwraca nazwy produktow w biezacej kolejnosci."""
        return [el.text.strip() for el in self.find_all(self.ITEM_NAMES)]

    def product_prices(self):
        """Zwraca ceny produktow jako liczby w biezacej kolejnosci."""
        elements = self.find_all(self.ITEM_PRICES)
        return [float(el.text.replace("$", "").strip()) for el in elements]

    def sort_by(self, option_value):
        """Wybiera opcje sortowania po wartosci: az, za, lohi lub hilo."""
        select = Select(self.find(self.SORT_SELECT))
        select.select_by_value(option_value)
        return self

    def add_product(self, product_name):
        """Dodaje wskazany produkt do koszyka po nazwie."""
        for card in self.find_all(self.ITEM_CARDS):
            name = card.find_element(*self.ITEM_NAMES).text.strip()
            if name == product_name:
                card.find_element(*self.ADD_BUTTON).click()
                return self
        raise ValueError(f"Nie znaleziono produktu o nazwie: {product_name}")

    def add_all_products(self):
        """Dodaje wszystkie produkty z katalogu do koszyka."""
        for button in self.find_all(self.ADD_BUTTON):
            button.click()
        return self

    def open_direct_expecting_redirect(self):
        """Wchodzi na katalog bez logowania i czeka na przekierowanie."""
        from pages.login_page import LoginPage

        self.driver.get(f"{self.base_url}/{self.PATH}")
        return LoginPage(self.driver, self.base_url).wait_for_page()
