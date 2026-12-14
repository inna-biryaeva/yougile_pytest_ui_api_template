from selenium import webdriver
from selenium.webdriver.chrome.options import Options
import pytest
import os

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Делает скриншот при падении теста."""
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        driver = item.funcargs.get("browser")
        if driver:
            # Создаем папку для скриншотов
            os.makedirs("screenshots", exist_ok=True)
            # Делаем скриншот
            screenshot_path = f"screenshots/{item.name}.png"
            driver.save_screenshot(screenshot_path)
            # Добавляем скриншот в Allure
            try:
                import allure
                with open(screenshot_path, "rb") as image_file:
                    allure.attach(image_file.read(), name="failure_screenshot",
                                  attachment_type=allure.attachment_type.PNG)
            except Exception:
                pass

@pytest.fixture
def browser():
    """Фикстура для создания и настройки браузера."""
    chrome_options = Options()

    driver = webdriver.Chrome(options=chrome_options)

    # Устанавливаем размер окна браузера (ширина, высота)
    driver.set_window_size(1920, 1080)
    driver.implicitly_wait(5)

    yield driver
    driver.quit()
