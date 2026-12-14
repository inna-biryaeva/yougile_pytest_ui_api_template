from selenium.webdriver.common.by import By
from pages.base_page import BasePage
import allure

class LoginPage(BasePage):
    """Page Object для страницы авторизации."""

    LOGIN_INPUT = (By.XPATH, "//input[@placeholder='E-mail' or @name='email' or @type='email']")
    PASSWORD_INPUT = (By.XPATH, "//input[@type='password']")

    def open_login_page(self) -> None:
        self.open("/team/")

    def login(self, login: str, password: str) -> None:
        with allure.step("Ввод учётных данных и отправка формы"):
            self.send_keys(self.LOGIN_INPUT, login)
            self.send_keys(self.PASSWORD_INPUT, password)
            self.click_by_js((By.XPATH, '//*[@id="root"]/div/div/div[1]/div/div[1]/form/div[3]'))

    def is_still_on_login_page(self) -> bool:
        with allure.step("Проверка, что авторизация не прошла"):
            return self.is_element_present(self.PASSWORD_INPUT, timeout=5)
