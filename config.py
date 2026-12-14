import os
from dotenv import load_dotenv

# Загружаем переменные из файла .env
load_dotenv()

class Config:
    BASE_API_URL: str = os.getenv("BASE_API_URL", "https://api.yougile.com/api-v2")
    BASE_UI_URL: str = os.getenv("BASE_UI_URL", "https://ru.yougile.com")
    YOUGILE_LOGIN: str = os.getenv("YOUGILE_LOGIN", "")
    YOUGILE_PASSWORD: str = os.getenv("YOUGILE_PASSWORD", "")
    YOUGILE_COMPANY_ID: str = os.getenv("YOUGILE_COMPANY_ID", "")

# Создаем глобальный экземпляр для удобного импорта
config = Config()
