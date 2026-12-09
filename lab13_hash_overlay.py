import re

TABLE_SIZE = 17


def read_words(filename):
    with open(filename, "r", encoding="utf-8") as file:
        text = file.read().lower()
    return re.findall(r"[a-zа-яё]+", text)


def hash_function(word):
    hash_value = 0
    for character in word:
        hash_value = (hash_value * 31 + ord(character)) % TABLE_SIZE
    return hash_value


def insert_with_overlay(table, word):
    start_index = hash_function(word)

    for step in range(TABLE_SIZE):
        index = (start_index + step) % TABLE_SIZE

        if table[index] is None:
            table[index] = [word, 1]
            return

        if table[index][0] == word:
            table[index][1] += 1
            return

    raise OverflowError("Хеш-таблица заполнена: невозможно добавить слово.")


words = read_words("text_input.txt")
table = [None] * TABLE_SIZE

for word in words:
    insert_with_overlay(table, word)

with open("hash_table_13.txt", "w", encoding="utf-8") as result:
    result.write("Хеш-таблица №13 (метод наложения / линейное пробирование)\n")
    result.write(f"Размер таблицы: {TABLE_SIZE}\n\n")
    for index, item in enumerate(table):
        if item is None:
            result.write(f"{index:2}: пусто\n")
        else:
            result.write(f"{index:2}: слово='{item[0]}', количество={item[1]}\n")

print("Готово. Результат записан в hash_table_13.txt")