"""
==================================================
File : single_linked_list.py

Generic Single Linked List

Digunakan untuk:

- Inventory Buku
- Data Generic lainnya

==================================================
"""

from __future__ import annotations

from typing import Generic, Optional, TypeVar, Callable

from data_structures.node import Node

T = TypeVar("T")


class SingleLinkedList(Generic[T]):
    """
    Generic Single Linked List
    """

    def __init__(self):

        self.head: Optional[Node[T]] = None

        self.tail: Optional[Node[T]] = None

        self.size = 0

    # ==========================================
    # Basic
    # ==========================================

    def is_empty(self) -> bool:

        return self.head is None

    def count(self) -> int:

        return self.size

    # ==========================================
    # Insert
    # ==========================================

    def insert_first(self, data: T):

        node = Node(data)

        if self.is_empty():

            self.head = self.tail = node

        else:

            node.next = self.head

            self.head = node

        self.size += 1

    def insert_last(self, data: T):

        node = Node(data)

        if self.is_empty():

            self.head = self.tail = node

        else:

            self.tail.next = node

            self.tail = node

        self.size += 1

    # ==========================================
    # Find
    # ==========================================

    def find(self, predicate: Callable[[T], bool]) -> Optional[T]:

        current = self.head

        while current:

            if predicate(current.data):

                return current.data

            current = current.next

        return None

    # ==========================================
    # Exists
    # ==========================================

    def exists(self, predicate: Callable[[T], bool]) -> bool:

        return self.find(predicate) is not None

    # ==========================================
    # Remove
    # ==========================================

    def remove(self, predicate: Callable[[T], bool]) -> bool:

        if self.is_empty():

            return False

        # remove head

        if predicate(self.head.data):

            self.head = self.head.next

            if self.head is None:

                self.tail = None

            self.size -= 1

            return True

        previous = self.head

        current = self.head.next

        while current:

            if predicate(current.data):

                previous.next = current.next

                if current == self.tail:

                    self.tail = previous

                self.size -= 1

                return True

            previous = current

            current = current.next

        return False

    # ==========================================
    # Update
    # ==========================================

    def update(
        self, predicate: Callable[[T], bool], updater: Callable[[T], None]
    ) -> bool:

        current = self.head

        while current:

            if predicate(current.data):

                updater(current.data)

                return True

            current = current.next

        return False

    # ==========================================
    # Display
    # ==========================================

    def display(self):

        if self.is_empty():

            print("Data kosong.")

            return

        current = self.head

        while current:

            print(current.data)

            current = current.next

    # ==========================================
    # Convert
    # ==========================================

    def to_list(self):

        result = []

        current = self.head

        while current:

            result.append(current.data)

            current = current.next

        return result

    # ==========================================
    # Clear
    # ==========================================

    def clear(self):

        self.head = None

        self.tail = None

        self.size = 0

    # ==========================================
    # Reverse
    # ==========================================

    def reverse(self):

        previous = None

        current = self.head

        self.tail = self.head

        while current:

            next_node = current.next

            current.next = previous

            previous = current

            current = next_node

        self.head = previous

    # ==========================================
    # Iterator
    # ==========================================

    def __iter__(self):

        current = self.head

        while current:

            yield current.data

            current = current.next

    # ==========================================
    # Length
    # ==========================================

    def __len__(self):

        return self.size
