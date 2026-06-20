def count_lines_and_words():
    try:
        with open("input.txt", "r", encoding="utf-8") as file:
            lines = file.readlines()

        line_count = len(lines)
        word_count = 0

        for line in lines:
            words = line.split()
            word_count += len(words)

        with open("statistics.txt", "w", encoding="utf-8") as out_file:
            out_file.write(f"Количество строк: {line_count}\n")
            out_file.write(f"Количество слов: {word_count}\n")

        print("Статистика успешно сохранена в файл.")
    except FileNotFoundError:
        print(f"Файл {"input.txt"} не найден.")


count_lines_and_words()
