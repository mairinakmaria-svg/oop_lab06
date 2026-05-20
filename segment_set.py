class Segment:
    def __init__(self, left, right):
        if left <= right:
            self.left = left
            self.right = right
        else:
            self.left = right
            self.right = left

    def __str__(self):
        return f"[{self.left}; {self.right}]"


class SegmentSetIterator:
    def __init__(self, segments):
        self._segments = sorted(segments, key=lambda s: (s.left, s.right))
        self._index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self._index >= len(self._segments):
            raise StopIteration

        value = self._segments[self._index]
        self._index += 1
        return value


class SegmentSet:
    def __init__(self):
        self._segments = []

    def add(self, left, right):
        self._segments.append(Segment(left, right))

    def __iter__(self):
        return SegmentSetIterator(self._segments)

    def __str__(self):
        return ", ".join(str(segment) for segment in self._segments)
