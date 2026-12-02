def external_sort(numbers, chunk_size):
    print("Исходный массив:", numbers)

    chunks = []

    for i in range(0, len(numbers), chunk_size):
        chunk = numbers[i:i + chunk_size]
        chunk.sort()
        chunks.append(chunk)

    print("Отсортированные части:")
    for chunk in chunks:
        print(chunk)

    while len(chunks) > 1:
        new_chunks = []

        for i in range(0, len(chunks), 2):
            if i + 1 < len(chunks):
                left = chunks[i]
                right = chunks[i + 1]

                merged = []
                a = 0
                b = 0

                while a < len(left) and b < len(right):
                    if left[a] <= right[b]:
                        merged.append(left[a])
                        a += 1
                    else:
                        merged.append(right[b])
                        b += 1

                merged.extend(left[a:])
                merged.extend(right[b:])

                new_chunks.append(merged)
                print(merged)

            else:
                new_chunks.append(chunks[i])

        chunks = new_chunks

    result = chunks[0]

    print("Результат:", result)

    return result


with open("input.txt", "r") as file:
    data = list(map(int, file.read().split()))

n = data[0]
numbers = data[1:]

chunk_size = 4

numbers = external_sort(numbers, chunk_size)