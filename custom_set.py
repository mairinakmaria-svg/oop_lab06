class CustomSetIterator:
    def __init__(self, items):
        self._items = sorted(items)
        self._index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self._index >= len(self._items):
            raise StopIteration

        value = self._items[self._index]
        self._index += 1
        return value


class CustomSet:
    def __init__(self):
        self._items = []

    def add(self, value):
        if value not in self._items:
            self._items.append(value)

    def remove(self, value):
        if value in self._items:
            self._items.remove(value)

    def __contains__(self, value):
        return value in self._items

    def __iter__(self):
        return CustomSetIterator(self._items)

    def __str__(self):
        return "{" + ", ".join(str(x) for x in self._items) + "}"
