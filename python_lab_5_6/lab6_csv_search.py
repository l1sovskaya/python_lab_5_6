# Практичні роботи 5–6. Завдання 2 (Лаб 6). Варіант 20
# Пошук країни з найнижчим і найвищим рівнем інфляції за кожен рік (2010–2019)

import csv

INPUT_CSV = "inflation_2010_2019.csv"


def load_inflation_by_year(filename):
    """Зчитування даних із CSV-файлу та групування за роками."""
    data_by_year = {}
    try:
        with open(filename, "r", encoding="utf-8") as file:
            reader = csv.DictReader(file, delimiter=";")
            for row in reader:
                country = row.get("Country", "").strip()
                year = row.get("Year", "").strip()
                val_str = row.get("Inflation (%)", "").strip()
                if not country or not year or not val_str:
                    continue
                try:
                    value = float(val_str.replace(",", "."))
                except ValueError:
                    continue

                if year not in data_by_year:
                    data_by_year[year] = []
                data_by_year[year].append((country, value))

        return data_by_year
    except FileNotFoundError:
        print(f"Помилка: файл '{filename}' не знайдено! Спочатку запустіть lab5_api.py.")
        return None
    except IOError as e:
        print(f"Помилка читання файлу '{filename}': {e}")
        return None


def find_min_max_per_year(data_by_year):
    """Пошук країн із мінімальною та максимальною інфляцією для кожного року."""
    results = []
    for year in sorted(data_by_year.keys()):
        entries = data_by_year[year]
        if not entries:
            continue
        min_country, min_val = min(entries, key=lambda x: x[1])
        max_country, max_val = max(entries, key=lambda x: x[1])
        results.append([
            year,
            min_country,
            round(min_val, 2),
            max_country,
            round(max_val, 2)
        ])
    return results


def save_results_to_csv(results, output_filename):
    """Збереження результатів пошуку у новий CSV-файл із заголовками."""
    try:
        with open(output_filename, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file, delimiter=";")
            writer.writerow([
                "Year",
                "Min_Country",
                "Min_Inflation (%)",
                "Max_Country",
                "Max_Inflation (%)"
            ])
            writer.writerows(results)
        print(f"\nРезультати успішно збережено у файл: {output_filename}")
        return True
    except IOError as e:
        print(f"Помилка запису файлу '{output_filename}': {e}")
        return False


def main():
    print("=== ПОШУК МІНІМАЛЬНОЇ ТА МАКСИМАЛЬНОЇ ІНФЛЯЦІЇ (2010–2019) ===")
    data_by_year = load_inflation_by_year(INPUT_CSV)
    if not data_by_year:
        return

    output_name = input(
        "Введіть назву вихідного CSV-файлу (наприклад, inflation_min_max.csv): "
    ).strip()
    if not output_name:
        output_name = "inflation_min_max.csv"
    elif not output_name.lower().endswith(".csv"):
        output_name += ".csv"

    results = find_min_max_per_year(data_by_year)
    if not results:
        print("Не вдалося знайти дані для оброблення.")
        return

    print("\n--- Результати пошуку по роках ---")
    print(f"{'Рік':<6} | {'Мін. країна':<28} | {'Мін. %':<10} | {'Макс. країна':<28} | {'Макс. %':<10}")
    print("-" * 92)
    for row in results:
        print(f"{row[0]:<6} | {row[1]:<28} | {row[2]:<10} | {row[3]:<28} | {row[4]:<10}")

    save_results_to_csv(results, output_name)


if __name__ == "__main__":
    main()
