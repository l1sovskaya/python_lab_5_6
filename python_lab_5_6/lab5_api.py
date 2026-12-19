# Практичні роботи 5–6. Завдання 1 (Лаб 5). Варіант 20
# Показник: Inflation, consumer prices (annual %) — код FP.CPI.TOTL.ZG
# Період: 2010–2019 роки

import requests
import json
import csv

# Основні параметри програми (винесено у змінні для повторного використання)
INDICATOR = "FP.CPI.TOTL.ZG"
DATE_RANGE = "2010:2019"
API_URL = (
    f"https://api.worldbank.org/v2/country/all/"
    f"indicator/{INDICATOR}?date={DATE_RANGE}&format=json&per_page=1000"
)
JSON_FILENAME = "inflation_2010_2019.json"
CSV_FILENAME = "inflation_2010_2019.csv"


def fetch_worldbank_data(url):
    """Одержання даних через API Світового банку з обробкою винятків."""
    all_records = []
    page = 1
    try:
        while True:
            paged_url = f"{url}&page={page}"
            response = requests.get(paged_url, timeout=15)
            if response.status_code != 200:
                print(f"Помилка HTTP-запиту: код відповіді {response.status_code}")
                return None

            data = response.json()
            if not isinstance(data, list) or len(data) < 2 or not data[1]:
                print("Помилка: отримано некоректні або порожні дані від API.")
                return None

            meta = data[0]
            all_records.extend(data[1])
            total_pages = int(meta.get("pages", 1))
            if page >= total_pages:
                break
            page += 1

        print(f"Дані успішно отримано (всього записів: {len(all_records)}).")
        return [meta, all_records]

    except requests.exceptions.RequestException as e:
        print(f"Помилка з'єднання під час HTTP-запиту: {e}")
        return None
    except ValueError as e:
        print(f"Помилка розбору JSON-відповіді: {e}")
        return None


def save_to_json(data, filename):
    """Збереження одержаних даних у JSON-файл."""
    if not data:
        print("Немає даних для збереження у JSON.")
        return False
    try:
        with open(filename, "w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=4)
        print(f"Створено файл: {filename}")
        return True
    except IOError as e:
        print(f"Помилка запису JSON-файлу: {e}")
        return False


def convert_json_to_csv(data, filename):
    """Перетворення JSON-даних у формат CSV (лише потрібні поля)."""
    if not data or len(data) < 2:
        print("Немає даних для перетворення у CSV.")
        return []

    csv_rows = []
    for item in data[1]:
        country = item.get("country", {}).get("value")
        year = item.get("date")
        value = item.get("value")
        if country and year and value is not None:
            csv_rows.append([country, year, value])

    try:
        with open(filename, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file, delimiter=";")
            writer.writerow(["Country", "Year", "Inflation (%)"])
            writer.writerows(csv_rows)
        print(f"Створено файл: {filename} (записано рядків: {len(csv_rows)})")
        return csv_rows
    except IOError as e:
        print(f"Помилка запису CSV-файлу: {e}")
        return []


def display_preview(data, csv_rows, limit=5):
    """Виведення фрагмента JSON та CSV даних на екран."""
    print(f"\n--- Зміст JSON (перші {limit} записів) ---")
    print("-" * 50)
    for item in data[1][:limit]:
        print(json.dumps(item, ensure_ascii=False, indent=4))

    print(f"\n--- Зміст CSV (перші {limit} записів) ---")
    print("-" * 50)
    print("Country;Year;Inflation (%)")
    for row in csv_rows[:limit]:
        print(f"{row[0]};{row[1]};{row[2]}")


def main():
    print("=== ОТРИМАННЯ ДАНИХ СВІТОВОГО БАНКУ (ВАРІАНТ 20) ===")
    data = fetch_worldbank_data(API_URL)
    if data:
        if save_to_json(data, JSON_FILENAME):
            csv_rows = convert_json_to_csv(data, CSV_FILENAME)
            if csv_rows:
                display_preview(data, csv_rows)


if __name__ == "__main__":
    main()
