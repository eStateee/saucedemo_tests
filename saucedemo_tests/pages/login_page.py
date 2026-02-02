from .base_page import BasePage
from playwright.sync_api import Page

class LoginPage(BasePage):
    URL = "https://www.saucedemo.com/"

    def __init__(self, page: Page):
        super().__init__(page)
        # Локаторы
        self.username_input = page.locator('[data-test="username"]')
        self.password_input = page.locator('[data-test="password"]')
        self.login_button = page.locator('[data-test="login-button"]')
        self.error_container = page.locator('[data-test="error"]')

    def navigate(self):
        self.open(self.URL)

    def login(self, username, password):
        """Выполняет вход с указанными учетными данными."""
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.login_button.click()
