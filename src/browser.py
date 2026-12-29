"""Tworzenie instancji przegladarki dla Selenium WebDriver."""

from selenium import webdriver

from config import WINDOW_SIZE

BROWSERS = {
    "chrome": (webdriver.Chrome, webdriver.ChromeOptions),
    "edge": (webdriver.Edge, webdriver.EdgeOptions),
    "firefox": (webdriver.Firefox, webdriver.FirefoxOptions),
}


def create_browser(name="firefox", headless=False):
    """Tworzy przegladarke z wylaczonym implicit wait i stalym oknem."""
    browser_class, options_class = BROWSERS[name]
    options = options_class()
    if headless:
        options.add_argument("--headless")

    driver = browser_class(options=options)
    driver.implicitly_wait(0)
    driver.set_window_size(*WINDOW_SIZE)
    return driver
