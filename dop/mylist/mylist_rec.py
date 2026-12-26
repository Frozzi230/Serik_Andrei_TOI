# Часть 1: MyList с рекурсивными __str__, __len__, append (O(n)).

class Node:
    __slots__ = ('value', 'next')

    def __init__(self, value):
        self.value = value
        self.next = None


class MyListRec:
    def __init__(self):
        self.head = None

    def append(self, value):
        if self.head is None:
            self.head = Node(value)
        else:
            self._append(self.head, value)

    def _append(self, node, value):
        if node.next is None:
            node.next = Node(value)
        else:
            self._append(node.next, value)

    def __len__(self):
        return self._len(self.head)

    def _len(self, node):
        if node is None:
            return 0
        return 1 + self._len(node.next)

    def __str__(self):
        return '[' + self._str(self.head) + ']'

    def _str(self, node):
        if node is None:
            return ''
        if node.next is None:
            return str(node.value)
        return str(node.value) + ', ' + self._str(node.next)


if __name__ == "__main__":
    m = MyListRec()
    for x in [1, 2, 3]:
        m.append(x)
    print(m, len(m))
