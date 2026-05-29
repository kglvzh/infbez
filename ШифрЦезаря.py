# Шифр Цезаря — шифрование и расшифровка с задаваемым шагом
# Работает с латинскими буквами A-Z и a-z, остальные символы не меняются

def caesar(text, shift, decode=False):
    """
    Функция шифрования и расшифровки шифром Цезаря
    text — исходный текст
    shift — шаг сдвига (целое число)
    decode — False = шифрование, True = расшифровка
    """
    result = ""

    # Если режим расшифровки, делаем сдвиг в обратную сторону
    if decode:
        shift = -shift

    for char in text:
        # Проверяем, является ли символ буквой
        if char.isalpha():
            # Определяем базовый код для заглавных или строчных букв
            if char.isupper():
                start = ord('A')  # Код 'A' = 65
            else:
                start = ord('a')  # Код 'a' = 97

            # Формула сдвига: (позиция_буквы + сдвиг) mod 26
            # ord(char) - start — это номер буквы от 0 до 25
            new_char = chr((ord(char) - start + shift) % 26 + start)
            result += new_char
        else:
            # Не буквы (пробелы, знаки препинания, цифры) остаются без изменений
            result += char

    return result


# Основная программа
if __name__ == "__main__":
    # Ввод данных пользователем
    text = input("Введите текст (на латинице): ")
    shift = int(input("Введите шаг сдвига (целое число, например 3): "))

    # Шифрование
    encrypted = caesar(text, shift, decode=False)
    print(f"\nЗашифрованный текст: {encrypted}")

    # Расшифровка (обратный сдвиг)
    decrypted = caesar(encrypted, shift, decode=True)
    print(f"Расшифрованный текст: {decrypted}")