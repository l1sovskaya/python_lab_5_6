# Практичні роботи 5–6. Завдання 2 (Лаб 6, частина про словник). Варіант 20
# Перетворення словника з Лаби 3 у JSON, пошук за полем та збереження результату

import json

INITIAL_JSON = "baggage_data.json"
RESULT_JSON = "baggage_search_result.json"

# Початковий словник із Практичної роботи 3 (Варіант 20)
baggage_data = {
    101: (3, 45.0),
    102: (1, 20.0),
    103: (2, 30.5),
    104: (4, 60.0),
    105: (1, 26.0),
    106: (2, 28.0),
    107: (5, 75.0),
    108: (1, 15.0),
    109: (3, 46.5),
    110: (2, 31.0)
}


def save_dict_to_json(data, filename):
    """Збереження словника у JSON-файл."""
    # Перетворюємо структуру у зручний для JSON формат
    json_ready = {
        str(b_id): {"items_count": val[0], "weight": val[1]}
        for b_id, val in data.items()
    }
    try:
        with open(filename, "w", encoding="utf-8") as file:
            json.dump(json_ready, file, ensure_ascii=False, indent=4)
        print(f"Створено файл: {filename}")
        return json_ready
    except IOError as e:
        print(f"Помилка запису JSON-файлу '{filename}': {e}")
        return None


def load_and_print_json(filename):
    """Зчитування та виведення змісту JSON-файлу на екран."""
    try:
        with open(filename, "r", encoding="utf-8") as file:
            data = json.load(file)
        print(f"\n--- Зміст файлу {filename} ---")
        print(json.dumps(data, ensure_ascii=False, indent=4))
        return data
    except FileNotFoundError:
        print(f"Помилка: файл '{filename}' не знайдено.")
        return None
    except (IOError, json.JSONDecodeError) as e:
        print(f"Помилка читання JSON-файлу '{filename}': {e}")
        return None


def search_by_items_count(data):
    """Пошук записів, де кількість речей >= заданому значенню."""
    while True:
        try:
            min_items = int(input("\nВведіть мінімальну кількість речей для пошуку: "))
            if min_items < 0:
                print("Помилка: кількість речей не може бути від'ємною.")
                continue
            break
        except ValueError:
            print("Помилка: введіть ціле число.")

    found = {
        b_id: info
        for b_id, info in data.items()
        if info["items_count"] >= min_items
    }
    return found, min_items


def main():
    print("=== ПЕРЕТВОРЕННЯ СЛОВНИКА У JSON ТА ПОШУК (ВАРІАНТ 20) ===")
    save_dict_to_json(baggage_data, INITIAL_JSON)

    loaded_data = load_and_print_json(INITIAL_JSON)
    if not loaded_data:
        return

    found_records, min_items = search_by_items_count(loaded_data)

    if not found_records:
        print(f"\nЗаписів із кількістю речей >= {min_items} не знайдено.")
        return

    print(f"\n--- Знайдено записи (кількість речей >= {min_items}) ---")
    print(json.dumps(found_records, ensure_ascii=False, indent=4))

    try:
        with open(RESULT_JSON, "w", encoding="utf-8") as file:
            json.dump(found_records, file, ensure_ascii=False, indent=4)
        print(f"\nРезультати пошуку збережено у файл: {RESULT_JSON}")
    except IOError as e:
        print(f"Помилка запису файлу '{RESULT_JSON}': {e}")


if __name__ == "__main__":
    main()
