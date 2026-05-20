class CustomListIterator:
    """Iterator for CustomList.

    It returns odd numbers in ascending order first,
    and then even numbers in descending order.
    """

    def __init__(self, items):
        odd = []
        even = []

        for item in items:
            if item % 2 != 0:
                odd.append(item)
            else:
                even.append(item)

        odd.sort()
        even.sort(reverse=True)

        self._items = odd + even
        self._index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self._index >= len(self._items):
            raise StopIteration

        value = self._items[self._index]
        self._index += 1
        return value


class CustomList:
    def __init__(self):
        self._items = []

    def add(self, value):
        self._items.append(value)

    def __iter__(self):
        return CustomListIterator(self._items)

    def __str__(self):
        return str(self._items)
