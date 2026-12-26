# Часть 2: MyList с O(1) append и полным набором методов.

class Node:
    __slots__ = ('value', 'next')

    def __init__(self, value):
        self.value = value
        self.next = None


class MyList:
    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0
        self._cache = None

    def _invalidate(self):
        self._cache = None

    def append(self, value):
        node = Node(value)
        self._size += 1
        self._invalidate()
        if self.head is None:
            self.head = self.tail = node
        else:
            self.tail.next = node
            self.tail = node

    def pop_left(self):
        if self.head is None:
            raise IndexError("pop from empty MyList")
        value = self.head.value
        self.head = self.head.next
        if self.head is None:
            self.tail = None
        self._size -= 1
        self._invalidate()
        return value

    def pop(self):
        if self.head is None:
            raise IndexError("pop from empty MyList")
        if self.head is self.tail:
            value = self.head.value
            self.head = self.tail = None
            self._size = 0
            self._invalidate()
            return value

        cur = self.head
        while cur.next is not self.tail:
            cur = cur.next
        value = self.tail.value
        cur.next = None
        self.tail = cur
        self._size -= 1
        self._invalidate()
        return value

    def extend(self, iterable):
        for x in iterable:
            self.append(x)

    def extendleft(self, iterable):
        vals = list(iterable)
        if not vals:
            return
        old_head = self.head
        new_head = Node(vals[0])
        cur = new_head
        for x in vals[1:]:
            cur.next = Node(x)
            cur = cur.next
        cur.next = old_head
        if old_head is None:
            self.tail = cur
        self.head = new_head
        self._size += len(vals)
        self._invalidate()

    def __getitem__(self, index):
        if index < 0:
            index += self._size
        if not (0 <= index < self._size):
            raise IndexError("index out of range")
        cur = self.head
        for _ in range(index):
            cur = cur.next
        return cur.value

    def __iter__(self):
        cur = self.head
        while cur is not None:
            yield cur.value
            cur = cur.next

    def __len__(self):
        return self._size

    def __str__(self):
        if self._cache is None:
            self._cache = '[' + ', '.join(map(str, self)) + ']'
        return self._cache


if __name__ == "__main__":
    m = MyList()
    m.extend([5, 6])
    m.extendleft([1, 2, 3])
    print(m)
    print(m[2])
    m.pop()
    print(m)
    m.pop_left()
    print(m)
    print(list(m))
