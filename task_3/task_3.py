import sys
from typing import List, Dict
 
#  для парсингу рядків логу.
def parse_log_line(line: str) -> dict:
    parts = line.strip().split(" ", 3)
    if len(parts) < 4:
        return None  # пропускаємо некоректні рядки
    date, time, level, message = parts
    return {"date": date, "time": time, "level": level, "message": message}

# для завантаження логів з файлу. 
def load_logs(file_path: str) -> list:
    logs = []
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            for line in file:
                log_entry = parse_log_line(line)
                if log_entry:
                    logs.append(log_entry)
    except FileNotFoundError:
        print(f"Файл '{file_path}' не знайдено.")
        sys.exit(1)
    except Exception as e:
        print(f"Помилка при читанні файлу: {e}")
        sys.exit(1)
    return logs

# для фільтрації логів за рівнем.
def filter_logs_by_level(logs: list, level: str) -> list:
    return list(filter(lambda log: log["level"].lower() == level.lower(), logs))

# для підрахунку записів за рівнем логування.
def count_logs_by_level(logs: list) -> dict:
    counts = {}
    for log in logs:
        level = log["level"]
        counts[level] = counts.get(level, 0) + 1
    return counts

# яка форматує та виводить результати. Вона приймає результати виконання функції count_logs_by_level.
def display_log_counts(counts: dict) :
    print("\nРівень логування | Кількість")
    print("-----------------|----------")
    for level, count in counts.items():
        print(f"{level:<16} | {count}")

def main():
    # Перевірка аргументів командного рядка
    if len(sys.argv) < 2:
        print("Використання: python task_3.py path/to/logfile.log [level]")
        sys.exit(1)

    file_path = sys.argv[1]
    level_filter = sys.argv[2] if len(sys.argv) > 2 else None

    # Завантажуємо логи
    logs = load_logs(file_path)

    # Підрахунок кількості за рівнями
    counts = count_logs_by_level(logs)
    display_log_counts(counts)

    # Якщо заданий рівень логування — показуємо деталі
    if level_filter:
        filtered = filter_logs_by_level(logs, level_filter)
        print(f"\nДеталі логів для рівня '{level_filter.upper()}':")
        if filtered:
            for log in filtered:
                print(f"{log['date']} {log['time']} - {log['message']}")
        else:
            print("Немає записів цього рівня.")


if __name__ == "__main__":
    main()