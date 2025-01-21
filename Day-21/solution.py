"""Day 21: A small singly linked list."""


class Node:
    def __init__(self, data, next_node=None):
        self.data = data
        self.next = next_node


class LinkedList:
    def __init__(self):
        self.head = None

    def push_front(self, data):
        """New node points to the old head."""
        self.head = Node(data, self.head)

    def append(self, data):
        """Walk to the last node and attach a new one."""
        if self.head is None:
            self.head = Node(data)
            return
        node = self.head
        while node.next:
            node = node.next
        node.next = Node(data)

    def reverse(self):
        """Flip every link in a single pass."""
        prev, curr = None, self.head
        while curr:
            following = curr.next     # save before overwriting
            curr.next = prev
            prev, curr = curr, following
        self.head = prev

    def to_list(self):
        values, node = [], self.head
        while node:
            values.append(node.data)
            node = node.next
        return values


if __name__ == "__main__":
    items = LinkedList()
    items.append(20)
    items.append(30)
    items.push_front(10)
    print(items.to_list())   # [10, 20, 30]
    items.reverse()
    print(items.to_list())   # [30, 20, 10]
