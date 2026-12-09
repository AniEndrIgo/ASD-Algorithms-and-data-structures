def radix_sort(arr):
    print("Исходный массив:", arr)

    positive = [x for x in arr if x >= 0]
    negative = [-x for x in arr if x < 0]

    def sort_positive(numbers):
        if not numbers:
            return numbers

        exp = 1
        max_num = max(numbers)

        while max_num // exp > 0:
            output = [0] * len(numbers)
            count = [0] * 10

            for num in numbers:
                digit = (num // exp) % 10
                count[digit] += 1

            for i in range(1, 10):
                count[i] += count[i - 1]

            for i in range(len(numbers) - 1, -1, -1):
                digit = (numbers[i] // exp) % 10
                output[count[digit] - 1] = numbers[i]
                count[digit] -= 1

            numbers = output
            print(numbers)

            exp *= 10

        return numbers

    positive = sort_positive(positive)
    negative = sort_positive(negative)

    negative = [-x for x in reversed(negative)]

    arr[:] = negative + positive

    print("Результат:", arr)


with open("input.txt", "r") as file:
    data = list(map(int, file.read().split()))

n = data[0]
numbers = data[1:]

radix_sort(numbers)

with open("output.txt", "w") as file:
    file.write(" ".join(map(str, numbers)))