from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:
    """Wspólne klocki dla wszystkich stron: klik i odczyt zawsze przez explicit wait.

    PATH to ścieżka strony względem base_url, więc ten sam Page Object zadziała
    na lokalnej atrapie i na dowolnym innym serwerze.
    """

    PATH = ""

    def __init__(self, driver: WebDriver, base_url: str, timeout: int = 5):
        self.driver = driver
        self.base_url = base_url
        self.wait = WebDriverWait(driver, timeout)

    @property
    def url(self) -> str:
        return self.base_url + self.PATH

    def open(self):
        self.driver.get(self.url)
        return self

    def click(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def text_of(self, locator) -> str:
        return self.visible(locator).text
