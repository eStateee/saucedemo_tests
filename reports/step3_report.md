# Отчет по Этапу 3: Реализация 5 тест-кейсов

## Выполненные действия
1.  **Написаны тесты** в `saucedemo_tests/tests/test_auth.py`:
    *   `test_successful_login`: Проверяет успешный вход (standard_user). Ожидает URL inventory.html.
    *   `test_wrong_password`: Проверяет ошибку при неверном пароле.
    *   `test_locked_out_user`: Проверяет ошибку заблокированного пользователя.
    *   `test_empty_fields`: Проверяет валидацию пустых полей.
    *   `test_performance_glitch_user`: Проверяет логин с задержкой (без sleep, Playwright auto-waiting).
2.  **Использованы декораторы Allure**:
    *   Класс тестов помечен `@allure.feature("Authentication")`.
    *   Каждый тест имеет понятный заголовок `@allure.title(...)`.
3.  **Использование Pytest-Playwright**:
    *   Тесты используют фикстуру `page`.
    *   Assertions c использованием `expect` из `playwright.sync_api` для надежности (auto-retrying assertions).

## Проверка
*   Запущена команда `pytest`.
*   Результат: **5 passed** (Все тесты прошли успешно).

## Статус
Этап 3 успешно завершен.
