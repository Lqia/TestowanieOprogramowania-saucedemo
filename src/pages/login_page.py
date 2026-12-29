"""Obiekt strony logowania Sauce Demo."""

from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from pages.inventory_page import InventoryPage


class LoginPage(BasePage):
    """Strona logowania aplikacji Sauce Demo."""

    PATH = ""
    MARKER = (By.ID, "login-button")

    USERNAME = (By.ID, "user-name")
    PASSWORD = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test='error']")

    def _fill_and_submit(self, username, password):
        """Wypelnia pola logowania i klika przycisk."""
        self.fill(self.USERNAME, username)
        self.fill(self.PASSWORD, password)
        self.click(self.LOGIN_BUTTON)

    def log_in(self, username, password):
        """Loguje uzytkownika i zwraca strone katalogu."""
        self._fill_and_submit(username, password)
        return InventoryPage(self.driver, self.base_url).wait_for_page()

    def log_in_expecting_failure(self, username, password):
        """Wysyla bledne dane i zostaje na stronie logowania."""
        self._fill_and_submit(username, password)
        return self.wait_for_page()

    def error_message(self):
        """Zwraca tresc bledu logowania."""
        return self.text(self.ERROR_MESSAGE)
