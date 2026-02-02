# Используем легковесный базовый образ Python
FROM python:3.10-slim

# Переменные окружения для оптимизации Python
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

# Копируем requirements.txt первым для кэширования слоя с зависимостями
COPY requirements.txt .

# Устанавливаем Python-зависимости
RUN pip install --no-cache-dir -r requirements.txt

# Устанавливаем системные зависимости только для Chromium и сам Chromium
RUN playwright install-deps chromium && \
    playwright install chromium

# Копируем остальной код приложения
COPY . .

# Запускаем тесты с генерацией Allure-отчетов
CMD ["pytest", "--alluredir=allure-results"]
