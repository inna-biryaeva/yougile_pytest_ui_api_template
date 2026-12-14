from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
from config import config
import allure

class BasePage:
    """Базовый класс для всех Page Objects."""

    ERROR_LOCATOR = (By.XPATH,
                     "//*[contains(@class, 'error') or contains(@class, 'danger') "
                     "or contains(normalize-space(.), 'Неверный') "
                     "or contains(normalize-space(.), 'Ошибка') "
                     "or contains(normalize-space(.), 'обязательно')]")

    def __init__(self, driver: WebDriver) -> None:
        self.driver = driver
        self.base_url = config.BASE_UI_URL

    def open(self, path: str = "") -> None:
        with allure.step(f"Открытие страницы: {self.base_url}{path}"):
            self.driver.get(f"{self.base_url}{path}")

    def find_element(self, locator: tuple[str, str], timeout: int = 10):
        return WebDriverWait(self.driver, timeout).until(
            EC.presence_of_element_located(locator)
        )

    def find_elements(self, locator: tuple[str, str], timeout: int = 10):
        WebDriverWait(self.driver, timeout).until(
            EC.presence_of_element_located(locator)
        )
        return self.driver.find_elements(*locator)

    def click(self, locator: tuple[str, str], timeout: int = 10) -> None:
        element = WebDriverWait(self.driver, timeout).until(
            EC.element_to_be_clickable(locator)
        )
        try:
            element.click()
        except Exception:
            self.driver.execute_script("arguments[0].click();", element)

    def click_by_js(self, locator: tuple[str, str], timeout: int = 10) -> None:
        element = self.find_element(locator, timeout)
        self.driver.execute_script("arguments[0].click();", element)

    def send_keys(self, locator: tuple[str, str], text: str, timeout: int = 10) -> None:
        element = WebDriverWait(self.driver, timeout).until(
            EC.element_to_be_clickable(locator)
        )
        element.clear()
        element.send_keys(text)

    def is_element_present(self, locator: tuple[str, str], timeout: int = 5) -> bool:
        try:
            self.find_element(locator, timeout)
            return True
        except Exception:
            return False

    def is_text_present(self, text: str, timeout: int = 10) -> bool:
        with allure.step(f"Проверка наличия текста: '{text}'"):
            locator = (By.XPATH, f"//*[contains(normalize-space(.), '{text}')]")
            return self.is_element_present(locator, timeout)

    def is_error_present(self, timeout: int = 5) -> bool:
        with allure.step("Проверка наличия ошибки"):
            return self.is_element_present(self.ERROR_LOCATOR, timeout)
