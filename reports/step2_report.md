# Отчет по Этапу 2: Реализация Page Object (POM)

## Выполненные действия
1.  **Создан базовый класс `BasePage`** (`saucedemo_tests/pages/base_page.py`):
    *   Содержит инициализацию драйвера (`page`).
    *   Метод `open` для перехода по URL.
2.  **Создан класс страницы логина `LoginPage`** (`saucedemo_tests/pages/login_page.py`):
    *   Наследуется от `BasePage`.
    *   Инкапсулирует локаторы (используются атрибуты `data-test`):
        *   Username: `[data-test="username"]`
        *   Password: `[data-test="password"]`
        *   Login Button: `[data-test="login-button"]`
        *   Error Container: `[data-test="error"]`
    *   Реализованы методы:
        *   `navigate()`: переход на страницу логина.
        *   `login(username, password)`: заполнение полей и нажатие кнопки входа.
        *   `get_error_text()`: получение текста ошибки.

## Проверка
*   Код написан в соответствии с принципами POM.
*   Локаторы вынесены в атрибуты класса или `__init__`.
*   Прямое использование `page.locator` в тестах будет исключено благодаря методам класса.

## Статус
Этап 2 успешно завершен.
