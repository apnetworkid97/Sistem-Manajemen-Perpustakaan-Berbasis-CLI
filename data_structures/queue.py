"""
====================================================
File : queue.py

Generic Queue

Digunakan untuk:

- Loan Queue
- Data Generic lainnya

FIFO (First In First Out)

====================================================
"""

from __future__ import annotations

from typing import Generic, Optional, TypeVar

from data_structures.node import Node

T = TypeVar("T")


class Queue(Generic[T]):
    """
    Generic Queue
    """

    def __init__(self):

        self.front: Optional[Node[T]] = None

        self.rear: Optional[Node[T]] = None

        self.size = 0

    # =====================================
    # Basic
    # =====================================

    def is_empty(self) -> bool:

        return self.front is None

    def count(self) -> int:

        return self.size

    # =====================================
    # Enqueue
    # =====================================

    def enqueue(self, data: T):

        node = Node(data)

        if self.is_empty():

            self.front = self.rear = node

        else:

            self.rear.next = node

            self.rear = node

        self.size += 1

    # =====================================
    # Dequeue
    # =====================================

    def dequeue(self) -> Optional[T]:

        if self.is_empty():

            return None

        data = self.front.data

        self.front = self.front.next

        if self.front is None:

            self.rear = None

        self.size -= 1

        return data

    # =====================================
    # Peek
    # =====================================

    def peek(self) -> Optional[T]:

        if self.is_empty():

            return None

        return self.front.data

    # =====================================
    # Contains
    # =====================================

    def contains(self, predicate):

        current = self.front

        while current:

            if predicate(current.data):

                return True

            current = current.next

        return False

    # =====================================
    # Find
    # =====================================

    def find(self, predicate):

        current = self.front

        while current:

            if predicate(current.data):

                return current.data

            current = current.next

        return None

    # =====================================
    # Clear
    # =====================================

    def clear(self):

        self.front = None

        self.rear = None

        self.size = 0

    # =====================================
    # Display
    # =====================================

    def display(self):

        if self.is_empty():

            print("Antrean kosong.")

            return

        current = self.front

        while current:

            print(current.data)

            current = current.next

    # =====================================
    # Convert
    # =====================================

    def to_list(self):

        result = []

        current = self.front

        while current:

            result.append(current.data)

            current = current.next

        return result

    # =====================================
    # Iterator
    # =====================================

    def __iter__(self):

        current = self.front

        while current:

            yield current.data

            current = current.next

    # =====================================
    # Length
    # =====================================

    def __len__(self):

        return self.size
