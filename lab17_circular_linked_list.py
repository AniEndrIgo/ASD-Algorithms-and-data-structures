def read_numbers(filename):
    with open(filename, "r", encoding="utf-8") as file:
        return [float(line.strip()) for line in file if line.strip()]


class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class CircularLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def append(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = self.tail = new_node
            new_node.next = new_node
        else:
            new_node.next = self.head
            self.tail.next = new_node
            self.tail = new_node

        self.size += 1

    def remove(self, value):
        if self.head is None:
            return False

        previous = self.tail
        current = self.head

        for _ in range(self.size):
            if current.data == value:
                if self.size == 1:
                    self.head = self.tail = None
                else:
                    previous.next = current.next
                    if current is self.head:
                        self.head = current.next
                    if current is self.tail:
                        self.tail = previous
                    self.tail.next = self.head

                self.size -= 1
                return True

            previous = current
            current = current.next

        return False

    def sort(self):
        if self.size < 2:
            return

        for _ in range(self.size - 1):
            current = self.head
            for _ in range(self.size - 1):
                next_node = current.next
                if current.data > next_node.data:
                    current.data, next_node.data = next_node.data, current.data
                current = current.next

    def to_list(self):
        result = []
        current = self.head
        for _ in range(self.size):
            result.append(current.data)
            current = current.next
        return result


numbers = read_numbers("numbers_input.txt")
linked_list = CircularLinkedList()

for number in numbers:
    linked_list.append(number)

print("До сортировки:", linked_list.to_list())
linked_list.sort()
print("После сортировки:", linked_list.to_list())
