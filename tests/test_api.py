import pytest
import allure
from api.yougile_client import YougileClient
from config import config

BOARD_ID = "2745aa41-b1d4-4693-b4e0-66c57385df57"
COLUMN_ID = "cac249cc-0c90-47f9-b974-b981ace000e7"

@pytest.fixture(scope="module")
def authorized_client():
    """Фикстура: авторизованный клиент для использования в тестах."""
    client = YougileClient()
    client.auth(
        login=config.YOUGILE_LOGIN,
        password=config.YOUGILE_PASSWORD,
        company_id=config.YOUGILE_COMPANY_ID
    )
    assert client.token != "", "Не удалось получить токен в фикстуре"
    return client

# --- ПОЗИТИВНЫЕ API ТЕСТЫ ---

@allure.feature("API: Авторизация")
@allure.story("Получение токена доступа")
def test_auth_success():
    """Позитивный тест: успешная авторизация и получение токена."""
    client = YougileClient()

    with allure.step("Отправка запроса на авторизацию"):
        client.auth(
            login=config.YOUGILE_LOGIN,
            password=config.YOUGILE_PASSWORD,
            company_id=config.YOUGILE_COMPANY_ID
        )
    with allure.step("Проверка наличия токена"):
        assert client.last_response.status_code in (200, 201)
        assert client.token != "", "Токен не был сохранен после авторизации"
        assert len(client.token) > 10, "Токен слишком короткий"

@allure.feature("API: Доски и колонки")
@allure.story("Получение списка колонок доски")
def test_get_columns_success(authorized_client):
    """Позитивный тест: получение колонок тестовой доски."""
    with allure.step("Отправка GET запроса на получение колонок"):
        columns = authorized_client.get_columns(BOARD_ID)
    with allure.step("Проверка структуры ответа"):
        response = authorized_client.last_response
        assert response.status_code == 200, response.text
        assert isinstance(columns, list), response.text
        assert len(columns) > 0, "Список колонок не должен быть пустым"
    with allure.step("Проверка наличия колонки 'New'"):
        column_ids = [column.get("id") for column in columns]
        assert COLUMN_ID in column_ids, response.text

@allure.feature("API: Задачи")
@allure.story("Создание новой задачи")
def test_create_task_success(authorized_client):
    """Позитивный тест: создание задачи в колонке 'New'."""
    task_title = "Тестовая задача из API"

    with allure.step("Отправка POST запроса на создание задачи"):
        task = authorized_client.create_task(task_title, COLUMN_ID)
    with allure.step("Проверка, что задача создана"):
        response = authorized_client.last_response
        assert response.status_code == 201, response.text
        assert task.get("id"), f"В ответе нет id задачи: {response.text}"
    with allure.step("Проверка заголовка созданной задачи через GET"):
        created_task = authorized_client.get_task(task["id"])
        assert authorized_client.last_response.status_code == 200
        assert created_task.get("title") == task_title, created_task

@allure.feature("API: Задачи")
@allure.story("Редактирование заголовка задачи")
def test_update_task_title_success(authorized_client):
    """Позитивный тест: изменение заголовка существующей задачи."""
    with allure.step("Создание задачи для редактирования"):
        task = authorized_client.create_task("Задача для редактирования",
                                            COLUMN_ID)
        task_id = task.get("id")
        assert task_id, "Не удалось получить id созданной задачи"

    new_title = "Обновлённая задача из API"

    with allure.step("Отправка запроса на изменение заголовка"):
        authorized_client.update_task_title(task_id, new_title)
        response = authorized_client.last_response
        assert response.status_code == 200, response.text

    with allure.step("Проверка нового заголовка через GET"):
        updated_task = authorized_client.get_task(task_id)
        assert updated_task.get("title") == new_title, updated_task

# --- НЕГАТИВНЫЕ API ТЕСТЫ ---

@allure.feature("API: Задачи")
@allure.story("Создание задачи с пустым заголовком")
def test_create_task_empty_title(authorized_client):
    """Негативный тест: пустой title не должен проходить валидацию."""
    with allure.step("Отправка POST запроса с пустым title"):
        authorized_client.create_task("", COLUMN_ID)
    with allure.step("Проверка, что возвращена ошибка"):
        response = authorized_client.last_response
        assert response.status_code in (400, 422), response.text

@allure.feature("API: Задачи")
@allure.story("Создание задачи в несуществующей колонке")
def test_create_task_invalid_column_id(authorized_client):
    """Негативный тест: несуществующий columnId."""
    invalid_column_id = "00000000-0000-0000-0000-000000000000"

    with allure.step("Отправка POST запроса с несуществующим columnId"):
        authorized_client.create_task("Задача с неверной колонкой",
                                      invalid_column_id)

    with allure.step("Проверка, что возвращена ошибка"):
        response = authorized_client.last_response
        assert response.status_code in (400, 404, 422), response.text
