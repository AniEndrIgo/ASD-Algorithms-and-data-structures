def read_numbers(filename):
    with open(filename, "r", encoding="utf-8") as file:
        return [float(line.strip()) for line in file if line.strip()]


class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class SinglyLinkedList:
    def __init__(self):
        self.head = None

    def append(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return

        current = self.head
        while current.next is not None:
            current = current.next
        current.next = new_node

    def remove(self, value):
        if self.head is None:
            return False

        if self.head.data == value:
            self.head = self.head.next
            return True

        current = self.head
        while current.next is not None:
            if current.next.data == value:
                current.next = current.next.next
                return True
            current = current.next
        return False

    def sort_by_digit_sum(self):
        if self.head is None:
            return

        changed = True
        while changed:
            changed = False
            current = self.head
            while current.next is not None:
                if current.data > current.next.data:
                    current.data, current.next.data = current.next.data, current.data
                    changed = True
                current = current.next

    def to_list(self):
        result = []
        current = self.head
        while current is not None:
            result.append(current.data)
            current = current.next
        return result



numbers = read_numbers("numbers_input.txt")
linked_list = SinglyLinkedList()

for number in numbers:
    linked_list.append(number)

print("До сортировки:", linked_list.to_list())
linked_list.sort_by_digit_sum()
print("После сортировки:", linked_list.to_list())
