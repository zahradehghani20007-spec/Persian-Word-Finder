
class CustomHeap:
    def __init__(self, is_min=True):
        self.heap = []
        self.is_min = is_min

    def _has_higher_priority(self, first, second):
        if self.is_min:
            return first < second

        return first > second

    def heapify_up(self, index):
        while index > 0:
            parent = (index - 1) // 2

            if self._has_higher_priority(
                self.heap[index], self.heap[parent]
            ):
                self.heap[index], self.heap[parent] = (
                    self.heap[parent], self.heap[index]
                )
                index = parent
            else:
                break

    def heapify_down(self, index):
        size = len(self.heap)

        while True:
            left = 2 * index + 1
            right = 2 * index + 2
            highest = index

            if (
                left < size
                and self._has_higher_priority(
                    self.heap[left], self.heap[highest]
                )
            ):
                highest = left

            if (
                right < size
                and self._has_higher_priority(
                    self.heap[right], self.heap[highest]
                )
            ):
                highest = right

            if highest == index:
                break

            self.heap[index], self.heap[highest] = (
                self.heap[highest], self.heap[index]
            )

            index = highest

    def push(self, value):
        self.heap.append(value)
        self.heapify_up(len(self.heap) - 1)

    def pop(self):
        if not self.heap:
            return None

        root = self.heap[0]
        last = self.heap.pop()

        if self.heap:
            self.heap[0] = last
            self.heapify_down(0)

        return root

    def peek(self):
        if not self.heap:
            return None

        return self.heap[0]

    def is_empty(self):
        return len(self.heap) == 0

    def size(self):
        return len(self.heap)
