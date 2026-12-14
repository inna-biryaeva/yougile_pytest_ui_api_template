import requests
from config import config


class YougileClient:
    """Клиент для взаимодействия с API YouGile."""

    def __init__(self) -> None:
        self.base_url: str = config.BASE_API_URL
        self.session: requests.Session = requests.Session()
        self.token: str = ""
        self.last_response: requests.Response | None = None

    @staticmethod
    def _extract_content(data: dict | list) -> list:
        """Списки в YouGile приходят как {"content": [...], "paging": {...}}."""
        if isinstance(data, list):
            return data
        return data.get("content", [])

    def auth(self, login: str, password: str, company_id: str) -> dict:
        """Авторизация в системе и сохранение токена."""
        url: str = f"{self.base_url}/auth/keys"
        headers: dict = {
            "Content-Type": "application/json",
            "Accept": "application/json"
        }
        data: dict = {
            "login": login,
            "password": password,
            "companyId": company_id
        }
        response = self.session.post(url, json=data, headers=headers)
        self.last_response = response
        json_response = response.json()

        if response.status_code in (200, 201):
            self.token = json_response.get("key", "")
            self.session.headers.update(
                {"Authorization": f"Bearer {self.token}"}
            )

        return json_response

    def get_boards(self) -> list:
        """Получение списка досок."""
        url: str = f"{self.base_url}/boards"
        response = self.session.get(url)
        self.last_response = response
        return self._extract_content(response.json())

    def get_columns(self, board_id: str) -> list:
        """Получение списка колонок доски."""
        url: str = f"{self.base_url}/columns"
        params: dict = {"boardId": board_id}
        response = self.session.get(url, params=params)
        self.last_response = response
        return self._extract_content(response.json())

    def get_task(self, task_id: str) -> dict:
        """Получение задачи по id."""
        url: str = f"{self.base_url}/tasks/{task_id}"
        response = self.session.get(url)
        self.last_response = response
        return response.json()

    def create_task(self, title: str, column_id: str) -> dict:
        """Создание задачи. В ответе приходит только id созданной задачи."""
        url: str = f"{self.base_url}/tasks"
        data: dict = {
            "title": title,
            "columnId": column_id
        }
        response = self.session.post(url, json=data)
        self.last_response = response
        return response.json()

    def update_task_title(self, task_id: str, new_title: str) -> dict:
        """Изменение заголовка задачи."""
        url: str = f"{self.base_url}/tasks/{task_id}"
        data: dict = {"title": new_title}
        response = self.session.put(url, json=data)
        self.last_response = response
        return response.json()
