
PROJECT: Persian Word Finder
SECTION: Sorted Linked List Pseudocode

1. CREATE NODE

ALGORITHM CreateNode(data)
    node.data ← data
    node.next ← None
    RETURN node
END


2. INSERT SORTED

ALGORITHM Insert(data)
    newNode ← CreateNode(data)

    IF head = None
        head ← newNode
        RETURN True

    IF ord(data) < ord(head.data)
        newNode.next ← head
        head ← newNode
        RETURN True

    current ← head

    IF ord(current.data) = ord(data)
        RETURN False

    WHILE current.next ≠ None
        IF ord(current.next.data) ≥ ord(data)
            BREAK
        current ← current.next

    IF current.next ≠ None AND
       ord(current.next.data) = ord(data)
        RETURN False

    newNode.next ← current.next
    current.next ← newNode

    RETURN True
END


3. SEARCH

ALGORITHM Search(data)
    current ← head

    WHILE current ≠ None
        IF current.data = data
            RETURN current.data

        IF ord(current.data) > ord(data)
            RETURN None

        current ← current.next

    RETURN None
END


4. DELETE

ALGORITHM Delete(data)
    IF head = None
        RETURN False

    IF head.data = data
        head ← head.next
        RETURN True

    current ← head

    WHILE current.next ≠ None
        IF current.next.data = data
            current.next ← current.next.next
            RETURN True

        IF ord(current.next.data) > ord(data)
            RETURN False

        current ← current.next

    RETURN False
END


5. TRAVERSE

ALGORITHM Traverse()
    result ← Empty List
    current ← head

    WHILE current ≠ None
        Add current.data to result
        current ← current.next

    RETURN result
END
