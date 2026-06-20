def sort_words():
    try:
        with open("words.txt", "r", encoding="utf-8") as file:
            words = [line.strip() for line in file if line.strip()]

        sorted_alphabetically = sorted(words)

        sorted_by_length = sorted(words, key=len)

        sorted_reverse = sorted(words, reverse=True)

        with open("sorted_alphabetically.txt", "w", encoding="utf-8") as f:
            f.write("\n".join(sorted_alphabetically) + "\n")

        with open("sorted_by_length.txt", "w", encoding="utf-8") as f:
            f.write("\n".join(sorted_by_length) + "\n")

        with open("sorted_reverse.txt", "w", encoding="utf-8") as f:
            f.write("\n".join(sorted_reverse) + "\n")

        print("Слова успешно отсортированы и записаны в три файла.")
    except FileNotFoundError:
        print(f"Файл {"words.txt"} не найден. Создайте его.")


sort_words()
