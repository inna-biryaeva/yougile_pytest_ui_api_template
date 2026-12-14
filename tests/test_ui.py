import allure
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from config import config
from pages.login_page import LoginPage
from pages.boards_page import BoardsPage
from pages.board_page import BoardPage

PROJECT_NAME = "Новый проект моей компании"

def login_and_open_board(browser):
    """Шаги 1, 2 и 3: Авторизация -> Проект -> Доска"""
    login_page = LoginPage(browser)

    with allure.step("Шаг 1: Авторизация"):
        login_page.open_login_page()
        login_page.login(login=config.YOUGILE_LOGIN, password=config.YOUGILE_PASSWORD)

    boards_page = BoardsPage(browser)
    boards_page.wait_for_menu_to_load(timeout=15)

    with allure.step(f"Шаг 2: Переход в проект '{PROJECT_NAME}'"):
        boards_page.open_project()
    boards_page.wait_for_menu_to_load(timeout=15)
    with allure.step("Шаг 3: Переход на доску 'Первая доска'"):
        boards_page.open_board()

    board_page = BoardPage(browser)
    board_page.wait_for_board_to_load(timeout=15)
    return board_page

@allure.feature("UI: Авторизация")
@allure.story("Успешная авторизация")
def test_ui_login_success(browser):
    login_page = LoginPage(browser)
    login_page.open_login_page()
    login_page.login(login=config.YOUGILE_LOGIN, password=config.YOUGILE_PASSWORD)

    boards_page = BoardsPage(browser)
    boards_page.wait_for_menu_to_load(timeout=15)
    assert boards_page.find_elements((By.XPATH, "//*[@id='loggedin-container']//div"))

@allure.feature("UI: Авторизация")
@allure.story("Негативный: неверный пароль")
def test_ui_login_wrong_password(browser):
    """Негативный тест: вход с неправильным паролем должен показать ошибку."""
    login_page = LoginPage(browser)
    login_page.open_login_page()
    login_page.login(login=config.YOUGILE_LOGIN, password="wrong_password_12345")

    with allure.step("Проверка появления сообщения об ошибке"):
        assert login_page.is_error_present(), "Сообщение об ошибке не появилось"
    with allure.step("Проверка, что авторизация НЕ прошла"):
        assert login_page.is_still_on_login_page(), "Неожиданно произошла авторизация"

@allure.feature("UI: Проекты")
@allure.story("Проверка отображения тестового проекта")
def test_ui_board_is_visible(browser):
    login_page = LoginPage(browser)
    login_page.open_login_page()
    login_page.login(login=config.YOUGILE_LOGIN, password=config.YOUGILE_PASSWORD)

    boards_page = BoardsPage(browser)
    boards_page.wait_for_menu_to_load(timeout=15)

    with allure.step(f"Проверка наличия проекта '{PROJECT_NAME}'"):
        assert boards_page.is_text_present(PROJECT_NAME)

@allure.feature("UI: Доски")
@allure.story("Подсчёт колонок на доске")
def test_ui_columns_count(browser):
    """Позитивный тест: на доске должно быть минимум 2 колонки."""
    board_page = login_and_open_board(browser)

    with allure.step("Подсчёт колонок"):
        columns_count = board_page.get_columns_count()

        # Выводим число прямо в отчёт Allure
        allure.attach(
            f"Количество найденных колонок: {columns_count}",
            name="Результат подсчёта",
            attachment_type=allure.attachment_type.TEXT
        )
    with allure.step("Проверка количества колонок"):
        assert columns_count >= 2, f"Ожидалось минимум 2 колонки, найдено: {columns_count}"

@allure.feature("UI: Задачи")
@allure.story("Создание задачи через UI")
def test_ui_create_task(browser):
    board_page = login_and_open_board(browser)
    task_name = f"Тестовая задача_{int(time.time())}"

    with allure.step("Добавление новой задачи"):
        board_page.click_add_task()
        board_page.type_and_save_task(task_name)
        board_page.wait_for_board_to_load(timeout=15)
    with allure.step("Проверка, что задача создана"):
        assert board_page.is_text_present(task_name)

@allure.feature("UI: Задачи")
@allure.story("Негативный: пустой заголовок задачи")
def test_ui_create_task_empty_title(browser):
    board_page = login_and_open_board(browser)

    with allure.step("Попытка создания задачи с пустым заголовком"):
        board_page.click_add_task()
        board_page.driver.switch_to.active_element.send_keys(Keys.ENTER)

    with allure.step("Проверка наличия ошибки валидации"):
        assert board_page.is_error_present()
