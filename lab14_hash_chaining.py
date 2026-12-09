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


def insert_with_chaining(table, word):
    index = hash_function(word)

    for item in table[index]:
        if item[0] == word:
            item[1] += 1
            return

    table[index].append([word, 1])



words = read_words("text_input.txt")
table = [[] for _ in range(TABLE_SIZE)]

for word in words:
    insert_with_chaining(table, word)

with open("hash_table_14.txt", "w", encoding="utf-8") as result:
    result.write("Хеш-таблица №14 (метод цепочек)\n")
    result.write(f"Размер таблицы: {TABLE_SIZE}\n\n")
    for index, bucket in enumerate(table):
        if not bucket:
            result.write(f"{index:2}: пусто\n")
        else:
            formatted = ", ".join(
                f"'{word}' (количество={count})" for word, count in bucket
            )
            result.write(f"{index:2}: {formatted}\n")

print("Готово. Результат записан в hash_table_14.txt")
