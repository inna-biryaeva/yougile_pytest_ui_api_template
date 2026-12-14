from selenium.webdriver.common.by import By
from pages.base_page import BasePage
import allure

class BoardsPage(BasePage):
    """Page Object для страницы проектов и досок."""

    def wait_for_menu_to_load(self, timeout: int = 15) -> None:
        with allure.step("Явное ожидание загрузки бокового меню"):
            self.find_element((By.XPATH, "//*[@id='loggedin-container']//div"), timeout)

    def open_project(self) -> None:
        with allure.step("Клик по проекту 'Новый проект моей компании'"):
            self.click_by_js((By.XPATH, '//*[@id="loggedin-container"]/div[2]/div[2]/div[2]/div/div/div[2]/div[1]/div/div/div/div[3]/div[2]/div[2]/div/div[2]/div[1]/div[1]'))

    def open_board(self) -> None:
        with allure.step("Клик по доске 'Первая доска'"):
            self.click_by_js((By.XPATH, '//*[@id="loggedin-container"]/div[2]/div[2]/div[2]/div[1]/div/div[1]/div[2]/div[1]/div/div/div/div[1]/div'))
