from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage
import allure

class BoardPage(BasePage):
    """Page Object для страницы конкретной доски."""

    def wait_for_board_to_load(self, timeout: int = 15) -> None:
        with allure.step("Явное ожидание загрузки доски"):
            self.find_element((By.XPATH, "//div[contains(@class, 'task') or contains(@class, 'card')]"), timeout)

    def get_columns_count(self) -> int:
        with allure.step("Подсчёт колонок на доске"):
            locator = (By.XPATH, "//span[contains(normalize-space(.), 'Добавить задачу')]")
            WebDriverWait(self.driver, 10).until(EC.presence_of_element_located(locator))
            return len(self.driver.find_elements(*locator))

    def click_add_task(self) -> None:
        with allure.step("Клик по кнопке 'Добавить задачу'"):
            self.click_by_js((By.XPATH, '//*[@id="loggedin-container"]/div[2]/div[2]/div[2]/div[1]/div/div[2]/div/div[2]/div/div[2]/div[3]/div[3]/div/div[2]/div/div[1]/div[3]/div/div[1]/span'))

    def type_and_save_task(self, title: str) -> None:
        with allure.step(f"Ввод названия задачи '{title}' и сохранение по Enter"):
            active_element = self.driver.switch_to.active_element
            active_element.send_keys(Keys.CONTROL + "a")
            active_element.send_keys(title)
            active_element.send_keys(Keys.ENTER)
