class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    """Singly Linked List implemented manually for item records."""
    def __init__(self):
        self.head = None
        self.length = 0

    def append(self, data):
        node = Node(data)
        if self.head is None:
            self.head = node
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = node
        self.length += 1

    def to_list(self):
        values, current = [], self.head
        while current:
            values.append(current.data)
            current = current.next
        return values

    def __len__(self):
        return self.length
