class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

       
        
        
class SortedLinkedList:
    def __init__(self):
        self.head = None

    def _get_char(self, data):
        if isinstance(data, str):
            char = data
        else:
            char = data.char

        if not isinstance(char, str) or len(char) != 1:
            raise ValueError("Each item must have exactly one character")

        return char

    def is_empty(self):
        return self.head is None

    def insert(self, data):
        new_char = self._get_char(data)
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return True

        head_char = self._get_char(self.head.data)

        if ord(new_char) < ord(head_char):
            new_node.next = self.head
            self.head = new_node
            return True

        current = self.head

        if ord(self._get_char(current.data)) == ord(new_char):
            return False

        while current.next is not None:
            next_char = self._get_char(current.next.data)

            if ord(next_char) >= ord(new_char):
                break

            current = current.next

        if current.next is not None:
            next_char = self._get_char(current.next.data)

            if ord(next_char) == ord(new_char):
                return False

        new_node.next = current.next
        current.next = new_node
        return True

    def search(self, char):
        target = self._get_char(char)
        current = self.head

        while current is not None:
            current_char = self._get_char(current.data)

            if ord(current_char) == ord(target):
                return current.data

            if ord(current_char) > ord(target):
                return None

            current = current.next

        return None

    def delete(self, char):
        target = self._get_char(char)

        if self.head is None:
            return False

        head_char = self._get_char(self.head.data)

        if ord(head_char) == ord(target):
            self.head = self.head.next
            return True

        current = self.head

        while current.next is not None:
            next_char = self._get_char(current.next.data)

            if ord(next_char) == ord(target):
                current.next = current.next.next
                return True

            if ord(next_char) > ord(target):
                return False

            current = current.next

        return False

    def traverse(self):
        result = []
        current = self.head

        while current is not None:
            result.append(current.data)
            current = current.next

        return result
