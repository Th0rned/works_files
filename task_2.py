def search_word_in_file():
    search_word = input("Введите слово для поиска: ").strip()

    if not search_word:
        print("Введено пустое слово.")
        return

    try:
        with open("text.txt", "r", encoding="utf-8") as file:
            lines = file.readlines()

        occurrences = 0
        line_numbers = []

        for index, line in enumerate(lines, start=1):
            words = [word.strip(".,!?\"'()[]{}") for word in line.lower().split()]
            count_in_line = words.count(search_word.lower())

            if count_in_line > 0:
                occurrences += count_in_line
                line_numbers.append(index)

        found = occurrences > 0
        status_text = "Да" if found else "Нет"
        lines_text = ", ".join(map(str, line_numbers)) if found else "Нет"

        result_message = (
            f"Слово для поиска: {search_word}\n"
            f"Найдено ли слово: {status_text}\n"
            f"Количество упоминаний: {occurrences}\n"
            f"Номера строк: {lines_text}\n"
        )

        print("\nРезультаты поиска: ")
        print(result_message)

        with open("search_results.txt", "w", encoding="utf-8") as out_file:
            out_file.write(result_message)

    except FileNotFoundError:
        print(f"Файл {"text.txt"} не найден.")


search_word_in_file()
