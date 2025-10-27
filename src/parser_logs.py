def parse_logs(log_file):
    log_levels = {}

    with open(log_file, 'r') as file:
        for line in file:
            level = line.split()[0]
            log_levels[level] = log_levels.get(level, 0) + 1

    return log_levels


if __name__ == "__main__":
    log_file_path = input("Введите путь к файлу логов: ")
    log_summary = parse_logs(log_file_path)

    print("Статистика по уровням логов:")
    for level, count in log_summary.items():
        print(f"{level}: {count}")