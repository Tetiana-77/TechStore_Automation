# TechStore Automation Framework

## Опис проєкту

**TechStore Automation Framework** — це фреймворк для автоматизованого тестування вебзастосунку інтернет-магазину на основі Python, Selenium WebDriver та Pytest.

Метою проєкту є автоматизація критичного шляху користувача під час оформлення покупки, забезпечення повторного запуску тестів та формування зрозумілих звітів за допомогою Allure.

Об'єкт тестування: [Swag Labs](https://www.saucedemo.com/).

## Технології

- Python 3.12
- Selenium WebDriver
- Pytest
- Allure Report
- Page Object Model (POM)
- Docker
- Chromium

## Структура проєкту

```text
TechStore_Automation/
│
├── pages/
│   ├── __init__.py
│   ├── base_page.py
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   └── checkout_page.py
│
├── tests/
│   ├── __init__.py
│   └── test_buying_process.py
│
├── utils/
│   ├── __init__.py
│   └── test_data.py
│
├── reports/
│
├── conftest.py
├── requirements.txt
├── pytest.ini
├── Dockerfile
├── .gitignore
└── README.md
```

## Архітектура фреймворку

У проєкті використано патерн Page Object Model (POM), який забезпечує розділення логіки тестування та взаємодії з вебсторінками.

Основні компоненти:

- **BasePage** — базовий клас із методами відкриття сторінок, пошуку елементів, кліків та отримання тексту з використанням явних очікувань WebDriverWait.
- **LoginPage** — опис сторінки авторизації.
- **InventoryPage** — опис каталогу товарів, сортування та додавання товарів до кошика.
- **CartPage** — перевірка товарів у кошику та перехід до оформлення замовлення.
- **CheckoutPage** — заповнення даних покупця та завершення покупки.
- **conftest.py** — налаштування та керування WebDriver за допомогою Pytest fixtures.
- **utils** — допоміжні функції для генерації тестових даних.
- **Allure** — формування звітів про результати тестування.

## Встановлення та запуск

### 1. Клонування репозиторію

```bash
git clone <посилання-на-репозиторій>
cd TechStore_Automation
```

### 2. Створення віртуального середовища

```bash
python -m venv venv
```

Активація у Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Встановлення залежностей

```bash
pip install -r requirements.txt
```

### 4. Запуск автоматизованих тестів

```bash
python -m pytest -v
```

## Allure Report

Для запуску тестів із формуванням результатів Allure:

```bash
python -m pytest -v --alluredir=reports/allure-results
```

Генерація HTML-звіту:

```bash
allure generate reports/allure-results -o reports/allure-report --clean
```

Відкриття звіту:

```bash
allure open reports/allure-report
```

Для роботи Allure Commandline необхідно попередньо встановити Allure та Java.

## Запуск у Docker

Проєкт підтримує запуск автоматизованих тестів в ізольованому середовищі Docker.

### 1. Створення Docker-образу

```bash
docker build -t techstore-automation .
```

### 2. Запуск контейнера

У PowerShell:

```powershell
docker run --rm -v "${PWD}/reports:/app/reports" techstore-automation
```

Результати тестування зберігаються в локальній папці `reports/allure-results`.

## Автоматизований тестовий сценарій

Реалізовано наскрізний сценарій успішного оформлення покупки:

1. Відкриття сторінки авторизації.
2. Вхід під тестовим користувачем.
3. Перевірка відкриття каталогу товарів.
4. Сортування товарів за назвою.
5. Додавання товару Sauce Labs Backpack до кошика.
6. Перехід до кошика.
7. Перевірка наявності товару.
8. Перехід до оформлення замовлення.
9. Заповнення інформації про покупця.
10. Завершення оформлення замовлення.
11. Перевірка повідомлення **Thank you for your order!**

## Результати тестування

Під час перевірки працездатності фреймворку тест успішно виконався локально та в Docker-контейнері.

Результат запуску в Docker:

```text
tests/test_buying_process.py::test_successful_buying_process PASSED

============================== 1 passed ==============================
```

## Висновок

У результаті виконання проєкту розроблено фреймворк автоматизованого тестування вебзастосунку з використанням Selenium WebDriver, Pytest та патерну Page Object Model.

Реалізовано наскрізний сценарій оформлення покупки, налаштовано явні очікування, інтегровано Allure для формування звітів та забезпечено можливість запуску тестів у Docker-контейнері.