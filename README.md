## Локальный запуск

1.  **Установка зависимостей**:
    ```bash
    pip install -r requirements.txt
    ```

2.  **Установка браузеров Playwright**:
    ```bash
    playwright install chromium
    ```

3.  **Запуск тестов**:
    ```bash
    pytest
    ```
    
    Для генерации отчетов Allure:
    ```bash
    pytest --alluredir=allure-results
    ```

## Запуск в Docker

В проекте настроен Dockerfile для запуска тестов в изолированном контейнере.

1.  **Сборка образа**:
    ```bash
    docker build -t saucetest .
    ```

2.  **Запуск тестов**:
    ```bash
    docker run saucetest
    ```

## Просмотр отчета

После выполнения тестов (локально) можно просмотреть отчет Allure:

```bash
allure serve allure-results
```

## Структура проекта

*   `saucedemo_tests/pages`: Page Object модели страниц.
*   `saucedemo_tests/tests`: Тестовые сценарии.
*   `conftest.py`: Фикстуры конфигурации тестов.
*   `Dockerfile`: Конфигурация для запуска в Docker.
