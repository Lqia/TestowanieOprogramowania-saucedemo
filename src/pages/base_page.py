"""Klasa bazowa dla wszystkich obiektow stron."""

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from config import TIMEOUT


class BasePage:
    """Wspolne metody czekania i obslugi elementow na stronie."""

    PATH = ""
    MARKER = (By.TAG_NAME, "body")

    def __init__(self, driver, base_url):
        self.driver = driver
        self.base_url = base_url.rstrip("/")
        self.wait = WebDriverWait(driver, TIMEOUT)

    def open(self):
        """Otwiera strone i czeka na jej zaladowanie."""
        url = f"{self.base_url}/{self.PATH}" if self.PATH else self.base_url
        self.driver.get(url)
        return self.wait_for_page()

    def wait_for_page(self):
        """Czeka na znacznik strony i zwraca self."""
        self.find(self.MARKER)
        return self

    def find(self, locator):
        """Czeka na widoczny element i zwraca go."""
        return self.wait.until(EC.visibility_of_element_located(locator))

    def find_all(self, locator):
        """Zwraca liste pasujacych elementow."""
        return self.driver.find_elements(*locator)

    def click(self, locator):
        """Czeka az element bedzie klikalny i klika go."""
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def fill(self, locator, text):
        """Czysci pole i wpisuje podany tekst."""
        field = self.find(locator)
        field.clear()
        field.send_keys(text)

    def text(self, locator):
        """Zwraca tekst wskazanego elementu."""
        return self.find(locator).text.strip()

    def current_url(self):
        """Zwraca biezacy adres URL."""
        return self.driver.current_url
