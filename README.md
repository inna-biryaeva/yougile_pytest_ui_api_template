# yougile_pytest_ui_api_template
Учебный репозиторий - Итоговый проект

## Шаблон для автоматизации тестирования на python

### Шаги

1. Склонировать репозиторий https://github.com/inna-biryaeva/yougile_pytest_ui_api_template.git
2. Установить зависимости:
   - pip install -r requirements.txt
3. Запустить тесты 'pytest'.
   - pytest tests/ -v -s
4. Запустить тесты и сохранить результаты в папку allure-results.
   - pytest tests/ --alluredir=allure-results --clean-alluredir
5. Открыть отчёт в браузере.
   - allure open allure-report

### Стек:
- pytest 8.3.3
- selenium 4.27.1
- requests 2.32.3
- allure-pytest 2.13.5
- python-dotenv 1.0.1
- IDE: PyCharm
- OS: Windows 10 Pro


### Структура:
```text
yougile_pytest_ui_api_template/
├── api/
│ ├── init.py
│ └── yougile_client.py
├── pages/
│ ├── base_page.py
│ ├── login_page.py
│ ├── boards_page.py
│ └── board_page.py
├── tests/
│ ├── test_api.py
│ └── test_ui.py
├── screenshots/
├── .env
├── .gitignore
├── config.py
├── conftest.py
├── requirements.txt
└── README.md
```

### Полезные ссылки
- [Подсказка по markdown](https://www.markdownguide.org/basic-syntax/)

### Библиотеки 
- pip install pytest
- pip install selenium
- pip install requests
- pip install allure-pytest
- pip install python-dotenv