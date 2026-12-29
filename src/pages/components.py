"""Wspolne komponenty uzywane na wielu stronach."""

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC


class Header:
    """Gorny pasek nawigacji po zalogowaniu."""

    MENU_BUTTON = (By.ID, "react-burger-menu-btn")
    LOGOUT_LINK = (By.ID, "logout_sidebar_link")
    CART_LINK = (By.CSS_SELECTOR, "[data-test='shopping-cart-link']")
    CART_BADGE = (By.CSS_SELECTOR, "[data-test='shopping-cart-badge']")

    def __init__(self, driver, wait, base_url):
        self.driver = driver
        self.wait = wait
        self.base_url = base_url

    def cart_count(self):
        """Zwraca liczbe produktow na ikonie koszyka albo 0 gdy brak."""
        badges = self.driver.find_elements(*self.CART_BADGE)
        if not badges:
            return 0
        return int(badges[0].text.strip())

    def open_cart(self):
        """Przechodzi do koszyka i zwraca CartPage."""
        from pages.cart_page import CartPage

        self.wait.until(EC.element_to_be_clickable(self.CART_LINK)).click()
        return CartPage(self.driver, self.base_url).wait_for_page()

    def log_out(self):
        """Otwiera menu, klika Logout i zwraca LoginPage."""
        from pages.login_page import LoginPage

        self.wait.until(EC.element_to_be_clickable(self.MENU_BUTTON)).click()
        self.wait.until(EC.element_to_be_clickable(self.LOGOUT_LINK)).click()
        return LoginPage(self.driver, self.base_url).wait_for_page()
