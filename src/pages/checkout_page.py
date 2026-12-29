"""Obiekty stron procesu zamowienia."""

from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from pages.components import Header


class CheckoutInfoPage(BasePage):
    """Krok 1 zamowienia: formularz danych dostawy."""

    PATH = "checkout-step-one.html"
    MARKER = (By.ID, "first-name")

    FIRST_NAME = (By.ID, "first-name")
    LAST_NAME = (By.ID, "last-name")
    POSTAL_CODE = (By.ID, "postal-code")
    CONTINUE_BUTTON = (By.ID, "continue")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test='error']")

    def __init__(self, driver, base_url):
        super().__init__(driver, base_url)
        self.header = Header(self.driver, self.wait, self.base_url)

    def _fill_and_continue(self, first_name, last_name, postal_code):
        """Wypelnia pola dostawy i klika Continue."""
        self.fill(self.FIRST_NAME, first_name)
        self.fill(self.LAST_NAME, last_name)
        self.fill(self.POSTAL_CODE, postal_code)
        self.click(self.CONTINUE_BUTTON)

    def submit_info(self, first_name, last_name, postal_code):
        """Wysyla poprawne dane i przechodzi do podsumowania."""
        self._fill_and_continue(first_name, last_name, postal_code)
        return CheckoutOverviewPage(self.driver, self.base_url).wait_for_page()

    def submit_info_expecting_error(self, first_name, last_name, postal_code):
        """Wysyla bledne dane i zostaje na formularzu z bledem."""
        self._fill_and_continue(first_name, last_name, postal_code)
        return self.wait_for_page()

    def error_message(self):
        """Zwraca tresc bledu walidacji formularza."""
        return self.text(self.ERROR_MESSAGE)


class CheckoutOverviewPage(BasePage):
    """Krok 2 zamowienia: podsumowanie kwot i finalizacja."""

    PATH = "checkout-step-two.html"
    MARKER = (By.ID, "finish")

    SUBTOTAL_LABEL = (By.CSS_SELECTOR, "[data-test='subtotal-label']")
    TAX_LABEL = (By.CSS_SELECTOR, "[data-test='tax-label']")
    TOTAL_LABEL = (By.CSS_SELECTOR, "[data-test='total-label']")
    FINISH_BUTTON = (By.ID, "finish")

    def __init__(self, driver, base_url):
        super().__init__(driver, base_url)
        self.header = Header(self.driver, self.wait, self.base_url)

    def _parse_amount(self, locator):
        """Wyciaga liczbe po znaku '$' z tekstu etykiety."""
        raw = self.text(locator)
        return float(raw.split("$")[-1].strip())

    def item_total(self):
        """Zwraca kwote netto za produkty."""
        return self._parse_amount(self.SUBTOTAL_LABEL)

    def tax(self):
        """Zwraca naliczony podatek."""
        return self._parse_amount(self.TAX_LABEL)

    def total(self):
        """Zwraca laczna kwote do zaplaty."""
        return self._parse_amount(self.TOTAL_LABEL)

    def finish(self):
        """Finalizuje zamowienie i przechodzi do potwierdzenia."""
        self.click(self.FINISH_BUTTON)
        return CheckoutCompletePage(self.driver, self.base_url).wait_for_page()


class CheckoutCompletePage(BasePage):
    """Krok 3 zamowienia: potwierdzenie zlozenia zamowienia."""

    PATH = "checkout-complete.html"
    MARKER = (By.CSS_SELECTOR, "[data-test='complete-header']")

    COMPLETE_HEADER = (By.CSS_SELECTOR, "[data-test='complete-header']")

    def __init__(self, driver, base_url):
        super().__init__(driver, base_url)
        self.header = Header(self.driver, self.wait, self.base_url)

    def confirmation_header(self):
        """Zwraca naglowek potwierdzenia zamowienia."""
        return self.text(self.COMPLETE_HEADER)
