
import unittest

from heap import CustomHeap


class TestCustomHeap(unittest.TestCase):

    def test_empty_heap(self):
        heap = CustomHeap()

        self.assertTrue(heap.is_empty())
        self.assertEqual(heap.size(), 0)
        self.assertIsNone(heap.peek())
        self.assertIsNone(heap.pop())

    def test_min_heap_single_element(self):
        heap = CustomHeap(is_min=True)
        heap.push(10)

        self.assertEqual(heap.peek(), 10)
        self.assertEqual(heap.pop(), 10)
        self.assertTrue(heap.is_empty())

    def test_min_heap_order(self):
        heap = CustomHeap(is_min=True)

        for value in [40, 10, 30, 20, 50]:
            heap.push(value)

        result = []

        while not heap.is_empty():
            result.append(heap.pop())

        self.assertEqual(result, [10, 20, 30, 40, 50])

    def test_max_heap_order(self):
        heap = CustomHeap(is_min=False)

        for value in [40, 10, 30, 20, 50]:
            heap.push(value)

        result = []

        while not heap.is_empty():
            result.append(heap.pop())

        self.assertEqual(result, [50, 40, 30, 20, 10])

    def test_duplicate_elements(self):
        heap = CustomHeap(is_min=True)

        for value in [5, 3, 5, 2, 3]:
            heap.push(value)

        result = []

        while not heap.is_empty():
            result.append(heap.pop())

        self.assertEqual(result, [2, 3, 3, 5, 5])

    def test_heap_property_after_push(self):
        heap = CustomHeap(is_min=True)

        for value in [40, 10, 30, 5, 20, 15]:
            heap.push(value)

        for i in range(len(heap.heap)):
            left = 2 * i + 1
            right = 2 * i + 2

            if left < len(heap.heap):
                self.assertLessEqual(
                    heap.heap[i], heap.heap[left]
                )

            if right < len(heap.heap):
                self.assertLessEqual(
                    heap.heap[i], heap.heap[right]
                )

    def test_heap_property_after_pop(self):
        heap = CustomHeap(is_min=True)

        for value in [40, 10, 30, 5, 20, 15]:
            heap.push(value)

        heap.pop()

        for i in range(len(heap.heap)):
            left = 2 * i + 1
            right = 2 * i + 2

            if left < len(heap.heap):
                self.assertLessEqual(
                    heap.heap[i], heap.heap[left]
                )

            if right < len(heap.heap):
                self.assertLessEqual(
                    heap.heap[i], heap.heap[right]
                )

    def test_max_heap_property(self):
        heap = CustomHeap(is_min=False)

        for value in [10, 40, 20, 50, 30]:
            heap.push(value)

        for i in range(len(heap.heap)):
            left = 2 * i + 1
            right = 2 * i + 2

            if left < len(heap.heap):
                self.assertGreaterEqual(
                    heap.heap[i], heap.heap[left]
                )

            if right < len(heap.heap):
                self.assertGreaterEqual(
                    heap.heap[i], heap.heap[right]
                )

    def test_size_after_operations(self):
        heap = CustomHeap()

        heap.push(10)
        heap.push(20)
        heap.push(30)

        self.assertEqual(heap.size(), 3)

        heap.pop()

        self.assertEqual(heap.size(), 2)


if __name__ == "__main__":
    unittest.main()
