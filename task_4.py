def caesar_cipher(text, shift=3):
    result = ""
    for char in text:
        result += chr(ord(char) + shift)
    return result


def process_encryption_decryption():
    try:
        with open("secret.txt", "r", encoding="utf-8") as f:
            secret_text = f.read()

        encrypted_text = caesar_cipher(secret_text, shift=3)

        with open("encrypted.txt", "w", encoding="utf-8") as f:
            f.write(encrypted_text)
        print("Файл secret.txt успешно зашифрован в encrypted.txt.")
    except FileNotFoundError:
        print("Ошибка: Файл secret.txt не найден.")
        return

    # 2. Расшифровка
    try:
        with open("encrypted.txt", "r", encoding="utf-8") as f:
            encrypted_content = f.read()

        decrypted_text = caesar_cipher(encrypted_content, shift=-3)

        with open("decrypted.txt", "w", encoding="utf-8") as f:
            f.write(decrypted_text)
        print("Файл encrypted.txt успешно расшифрован в decrypted.txt.")
    except FileNotFoundError:
        print("Файл encrypted.txt не найден.")


process_encryption_decryption()
