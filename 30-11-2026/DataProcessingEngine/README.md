# Data Processing Engine

Консольна програма на Python для потокової обробки CSV-файлу з продажами, валідації записів та формування аналітичного звіту без використання сторонніх бібліотек.

## Як це працює

1. **Потокове зчитування (`generators/sales_generator.py`):** функція-генератор `read_sales()` читає файл `data/sales.csv` порціями по 20 рядків
2. **Валідація (`models/sale.py`):** кожен рядок перетворюється на об'єкт класу `Sale`. У конструкторі перевіряється наявність усіх полів, коректність чисел (`quantity > 0`, `price > 0`) та допустимий статус (`completed`, `pending`, `cancelled`, `refunded`). Некоректні рядки пропускаються.
3. **Аналітика (`services/analytics.py`):** клас `SalesAnalytics` поступово накопичує статистику (загальну кількість продажів, виручку за статусом `completed`, середній чек, найпопулярніший товар, найприбутковішу категорію та топ-5 товарів).
4. **Звіт (`reports/sales_report.txt`):** після завершення обробки всіх батчів підсумковий звіт зберігається у текстовий файл.

## Структура проєкту

```text
data_processing_engine/
├── data/
│   └── sales.csv
├── generators/
│   ├── __init__.py
│   └── sales_generator.py
├── models/
│   ├── __init__.py
│   └── sale.py
├── services/
│   ├── __init__.py
│   └── analytics.py
├── reports/
│   └── sales_report.txt
├── main.py
└── README.md