def combine_files(input_files=["file1.txt", "file2.txt", "file3.txt"]):
    with open("combined.txt", "w", encoding="utf-8") as result_file:
        for filename in input_files:
            result_file.write(f"=== Содержимое {filename} ===\n")
            try:
                with open(filename, "r", encoding="utf-8") as f:
                    content = f.read()
                    result_file.write(content)
                    if content and not content.endswith("\n"):
                        result_file.write("\n")
            except FileNotFoundError:
                result_file.write("[Файл не найден]\n")
            result_file.write("\n")

    print(f"Файлы успешно объединены в {"combined.txt"}.")


combine_files()
