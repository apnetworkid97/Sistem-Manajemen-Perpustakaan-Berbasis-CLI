"""
====================================================
File : double_linked_list.py

Generic Double Linked List

Digunakan untuk:
- History Activity
- Data Generic lainnya

====================================================
"""

from __future__ import annotations

from typing import Generic, Optional, TypeVar, Callable

from data_structures.double_node import DoubleNode

T = TypeVar("T")


class DoubleLinkedList(Generic[T]):
    """
    Generic Double Linked List
    """

    def __init__(self):

        self.head: Optional[DoubleNode[T]] = None
        self.tail: Optional[DoubleNode[T]] = None
        self.size = 0

    # =====================================
    # Basic
    # =====================================

    def is_empty(self) -> bool:

        return self.head is None

    def count(self) -> int:

        return self.size

    # =====================================
    # Insert First
    # =====================================

    def insert_first(self, data: T):

        node = DoubleNode(data)

        if self.is_empty():

            self.head = self.tail = node

        else:

            node.next = self.head
            self.head.prev = node
            self.head = node

        self.size += 1

    # =====================================
    # Insert Last
    # =====================================

    def insert_last(self, data: T):

        node = DoubleNode(data)

        if self.is_empty():

            self.head = self.tail = node

        else:

            node.prev = self.tail
            self.tail.next = node
            self.tail = node

        self.size += 1

    # =====================================
    # Find
    # =====================================

    def find(self, predicate: Callable[[T], bool]) -> Optional[T]:

        current = self.head

        while current:

            if predicate(current.data):
                return current.data

            current = current.next

        return None

    # =====================================
    # Exists
    # =====================================

    def exists(self, predicate: Callable[[T], bool]) -> bool:

        return self.find(predicate) is not None

    # =====================================
    # Remove
    # =====================================

    def remove(self, predicate: Callable[[T], bool]) -> bool:

        if self.is_empty():
            return False

        current = self.head

        while current:

            if predicate(current.data):

                # hanya satu node
                if self.head == self.tail:

                    self.head = None
                    self.tail = None

                # hapus head
                elif current == self.head:

                    self.head = current.next
                    self.head.prev = None

                # hapus tail
                elif current == self.tail:

                    self.tail = current.prev
                    self.tail.next = None

                # hapus tengah
                else:

                    current.prev.next = current.next
                    current.next.prev = current.prev

                self.size -= 1
                return True

            current = current.next

        return False

    # =====================================
    # Update
    # =====================================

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

    # =====================================
    # Display Forward
    # =====================================

    def display_forward(self):

        current = self.head

        while current:

            print(current.data)

            current = current.next

    # =====================================
    # Display Backward
    # =====================================

    def display_backward(self):

        current = self.tail

        while current:

            print(current.data)

            current = current.prev

    # =====================================
    # To List
    # =====================================

    def to_list(self):

        result = []

        current = self.head

        while current:

            result.append(current.data)

            current = current.next

        return result

    # =====================================
    # Clear
    # =====================================

    def clear(self):

        self.head = None
        self.tail = None
        self.size = 0

    # =====================================
    # Iterator
    # =====================================

    def __iter__(self):

        current = self.head

        while current:

            yield current.data

            current = current.next

    # =====================================
    # Length
    # =====================================

    def __len__(self):

        return self.size
