"""Data structures Module"""

# Aracely F
# CIS 226
# Oct. 26, 2026


class Stack:
    """Class for stack"""

    class Node:
        """Node in stack"""

        def __init__(self):
            """Constructor"""
            self.droid = None
            self.next = None

    def __init__(self):
        """Constructor"""
        self._head = None
        self._tail = None
        self._size = 0

    @property
    def is_empty(self):
        """Whether the linked list is empty or not"""
        return self._head is None

    @property
    def size(self):
        """Property for size"""
        return self._size

    def add_droid_to_stack(self, droid):
        """Add droid to a stack"""

        # Store tail in a variable
        old_tail = self._tail
        # Create new node as tail and assign droid
        self._tail = self.Node()
        self._tail.droid = droid
        # Check to see if first node
        if self._size == 0:
            # If so, set head to tail
            self._head = self._tail
        else:
            # Make old tail's next point to new tail
            old_tail.next = self._tail

        # Increment the size of the list
        self._size += 1


class Queue:
    """Class for queue"""

    class Node:
        """Node in queue"""

        def __init__(self):
            """Constructor"""
            self.droid = None
            self.next = None

    def __init__(self):
        """Constructor"""
        self._head = None
        self._tail = None
        self._size = 0

    @property
    def is_empty(self):
        """Whether the linked list is empty or not"""
        return self._head is None

    @property
    def size(self):
        """Property for size"""
        return self._size
