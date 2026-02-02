import pytest
import allure
from playwright.sync_api import expect
from saucedemo_tests.pages.login_page import LoginPage


@allure.feature("Authentication")
class TestAuth:

    @allure.title("Успешная авторизация")
    def test_successful_login(self, login_page, page):
        """Тест успешной авторизации стандартного пользователя."""
        login_page.login("standard_user", "secret_sauce")
        
        # Проверка: URL изменился на страницу инвентаря
        expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
        # Дополнительная проверка: список товаров виден
        expect(page.locator(".inventory_list")).to_be_visible()

    @allure.title("Негативные сценарии авторизации")
    @pytest.mark.parametrize("username,password,expected_error", [
        ("standard_user", "wrong_pass", "Username and password do not match"),
        ("locked_out_user", "secret_sauce", "this user has been locked out"),
        ("", "", "Username is required"),
    ])
    def test_login_negative_scenarios(self, login_page, username, password, expected_error):
        """Параметризованный тест негативных сценариев авторизации."""
        login_page.login(username, password)
        
        # Проверка: сообщение об ошибке содержит ожидаемый текст
        expect(login_page.error_container).to_contain_text(expected_error)

    @allure.title("Performance Glitch (Медленный логин)")
    def test_performance_glitch_user(self, login_page, page):
        """Тест авторизации пользователя с задержкой загрузки."""
        # Этот пользователь имеет задержку при логине, Playwright автоматически дождется
        login_page.login("performance_glitch_user", "secret_sauce")
        
        # Проверка: URL изменился на страницу инвентаря (с увеличенным таймаутом)
        expect(page).to_have_url("https://www.saucedemo.com/inventory.html", timeout=10000)
        # Дополнительная проверка: список товаров виден
        expect(page.locator(".inventory_list")).to_be_visible()
