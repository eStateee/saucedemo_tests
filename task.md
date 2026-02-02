Техническое задание: AQA Python (Playwright + Docker)
Общая информация
Цель: Автоматизация проверки логина на сайте https://www.saucedemo.com/.
Инструменты: Python 3.10, Playwright, Pytest, Allure.
Принципы: Page Object Model (POM), строгая типизация, отсутствие хардкода (sleep).
Этап 1: Структура проекта и зависимости
Задача разработчика: Создать скелет проекта и настроить окружение.

Требования:

Файл requirements.txt должен содержать:
playwright
pytest
pytest-playwright
allure-pytest
Структура каталогов:
text

saucedemo_tests/
├── pages/               # Page Objects
│   ├── base_page.py
│   └── login_page.py
├── tests/               # Тесты
│   └── test_auth.py
├── Dockerfile
├── requirements.txt
├── conftest.py          # Фикстуры Pytest
└── README.md
Как проверить этот этап:

Убедиться, что pip install -r requirements.txt проходит без ошибок.
Этап 2: Реализация Page Object (POM)
Задача разработчика: Описать взаимодействие со страницей логина в отдельном классе, отделив логику от тестов.

Требования к pages/login_page.py:

Класс LoginPage должен наследоваться от базового класса (если есть) или принимать Page в конструкторе.
Локаторы (использовать атрибуты data-test, так как они самые надежные на этом сайте):
Username: [data-test="username"]
Password: [data-test="password"]
Login Button: [data-test="login-button"]
Error Container: [data-test="error"]
Методы:
navigate(): переход на главную страницу.
login(user, password): цепочка действий (fill username -> fill password -> click login).
get_error_text(): возвращает текст ошибки (string).
Как проверить этот этап:

Посмотреть код. В файлах тестов не должно быть выражений вида page.locator(...) или page.fill(...). Только вызовы методов: login_page.login(...).
Этап 3: Реализация 5 тест-кейсов
Задача разработчика: Написать тесты в файле tests/test_auth.py.

Общие требования:

Использовать фикстуру page из pytest-playwright.
Каждый тест должен быть размечен декоратором @allure.title(...).
Все проверки (asserts) должны быть понятными.
Сценарии:

Успешная авторизация

Вход: standard_user / secret_sauce
Проверка: URL равен https://www.saucedemo.com/inventory.html ИЛИ виден элемент списка товаров (.inventory_list).
Неверный пароль

Вход: standard_user / wrong_pass
Проверка: URL не изменился, текст ошибки содержит "Epic sadface: Username and password do not match".
Заблокированный пользователь

Вход: locked_out_user / secret_sauce
Проверка: Текст ошибки содержит "Epic sadface: Sorry, this user has been locked out."
Пустые поля

Вход: Пустые строки.
Проверка: Текст ошибки содержит "Epic sadface: Username is required".
Performance Glitch (Медленный логин)

Вход: performance_glitch_user / secret_sauce
Требование: Тест не должен использовать принудительные ожидания (time.sleep). Playwright должен сам дождаться загрузки элементов (Auto-waiting).
Проверка: Успешный переход на страницу инвентаря.
Как проверить этот этап:

Запустить pytest. Все 5 тестов должны быть зелеными (passed).
Этап 4: Docker
Задача разработчика: Упаковать тесты в контейнер для запуска на любой машине без установки Python.

Требования к Dockerfile:

Base Image: Использовать официальный образ Microsoft, чтобы не устанавливать браузеры вручную.
Рекомендуемый образ: mcr.microsoft.com/playwright/python:v1.40.0-jammy (версия может быть новее).
Рабочая директория: /app.
Команда запуска: При старте контейнера должны прогоняться тесты и сохраняться результаты Allure.
Пример ожидаемого содержания Dockerfile:

Dockerfile

FROM mcr.microsoft.com/playwright/python:v1.40.0-jammy
WORKDIR /app
COPY . .
RUN pip install -r requirements.txt
CMD ["pytest", "--alluredir=allure-results"]
Как проверить этот этап: Выполнить команды в терминале (должно пройти успешно):

Bash

docker build -t saucetest .
docker run saucetest
Этап 5: Документация
Задача разработчика: Написать README.md.

Требования: Файл должен содержать 3 раздела:

Локальный запуск:
pip install -r requirements.txt
playwright install chromium
pytest
Запуск в Docker: Команды build и run.
Просмотр отчета: Команда allure serve allure-results.