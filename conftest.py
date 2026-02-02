
import pytest
from playwright.sync_api import Page
from saucedemo_tests.pages.login_page import LoginPage


@pytest.fixture
def login_page(page: Page) -> LoginPage:
    """Фикстура для инициализации страницы логина."""
    login_page = LoginPage(page)
    login_page.navigate()
    return login_page


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Хук для создания скриншотов при падении тестов."""
    outcome = yield
    rep = outcome.get_result()
    
    if rep.when == "call" and rep.failed:
        # Получаем page из фикстур теста
        page = item.funcargs.get("page")
        if page:
            # Создаем скриншот
            screenshot_path = f"allure-results/{item.name}_failure.png"
            page.screenshot(path=screenshot_path)
            
            # Прикрепляем к Allure-отчету
            try:
                import allure
                allure.attach.file(
                    screenshot_path,
                    name=f"{item.name}_failure",
                    attachment_type=allure.attachment_type.PNG
                )
            except ImportError:
                pass  # Allure не установлен
