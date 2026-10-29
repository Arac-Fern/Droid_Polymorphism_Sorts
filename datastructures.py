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
            self.data = None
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

    def push(self, data):
        """Add a new element to the front of the linked list."""

        # Make a new variable to also reference the head of the list
        old_head = self._head
        # Make a new node and assign it to the head variable
        self._head = self.Node()
        # Set the data on the new node
        self._head.data = data
        # Make the next property of the Node point to the old head
        self._head.next = old_head
        # ensure that is we are adding the very first node to the LL
        # that the tail will be pointing to the new node we create.
        if self._size == 0:
            # Make tail equal to head
            self._tail = self._head

        # Increment the size of the list
        self._size += 1

    def pop(self):
        """Remove an element from the front of the linked list."""

        # If the list is empty raise an error
        if self.is_empty:
            raise IndexError("Nothing to remove. List is empty.")

        # Let's get the data to return
        data = self._head.data
        # Move the head pointer to the next in the list
        self._head = self._head.next

        # Check to see if we just removed the last node from the list.
        if self.is_empty:
            # If so, tail needs to be set to None
            self._tail = None

        # Decrease the size of the list
        self._size -= 1

        # Return the data
        return data


class Queue:
    """Class for queue"""

    class Node:
        """Node in queue"""

        def __init__(self):
            """Constructor"""
            self.data = None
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

    def pnqueue(self, data):
        """Add a new element to the back of the linked list."""
        # Make pointer to the tail called old tail
        old_tail = self._tail
        # Make a new node and assign it to the tail variable
        self._tail = self.Node()
        # Assign the data and set the next pointer
        self._tail.data = data
        self._tail.next = None  # Not needed due to constructor. Added for clarity.
        # Check to see if first node. If so,
        # Make the head pointer the same as tail pointer
        if self._size == 0:
            self._head = self._tail
        else:
            # Make old tail's next point to nw tail
            old_tail.next = self._tail

        # Increment the size of the list
        self._size += 1

    def dequeue(self):
        """Remove an element from the front of the linked list."""

        # If the list is empty raise an error
        if self.is_empty:
            raise IndexError("Nothing to remove. List is empty.")

        # Let's get the data to return
        data = self._head.data
        # Move the head pointer to the next in the list
        self._head = self._head.next

        # Check to see if we just removed the last node from the list.
        if self.is_empty:
            # If so, tail needs to be set to None
            self._tail = None

        # Decrease the size of the list
        self._size -= 1

        # Return the data
        return data
