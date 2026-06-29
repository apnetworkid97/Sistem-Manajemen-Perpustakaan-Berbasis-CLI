"""
==================================================
File : circular_single_linked_list.py

Generic Circular Singly Linked List

Digunakan untuk:
- Favorite Buku

==================================================
"""

from __future__ import annotations

from typing import Generic, Optional, TypeVar, Callable

from data_structures.node import Node

T = TypeVar("T")


class CircularSingleLinkedList(Generic[T]):

    def __init__(self):

        self.head: Optional[Node[T]] = None
        self.tail: Optional[Node[T]] = None

        # pointer untuk next()
        self.current: Optional[Node[T]] = None

        self.size = 0

    # ======================================

    def is_empty(self):

        return self.head is None

    def count(self):

        return self.size

    # ======================================
    # APPEND
    # ======================================

    def append(self, data: T):

        node = Node(data)

        if self.is_empty():

            self.head = self.tail = node

            node.next = node

            self.current = node

        else:

            node.next = self.head

            self.tail.next = node

            self.tail = node

        self.size += 1

    # ======================================
    # FIND
    # ======================================

    def find(self, predicate):

        if self.is_empty():

            return None

        current = self.head

        while True:

            if predicate(current.data):

                return current.data

            current = current.next

            if current == self.head:
                break

        return None

    # ======================================
    # EXISTS
    # ======================================

    def exists(self, predicate):

        return self.find(predicate) is not None

    # ======================================
    # REMOVE
    # ======================================

    def remove(self, predicate):

        if self.is_empty():

            return False

        current = self.head
        previous = self.tail

        while True:

            if predicate(current.data):

                # hanya satu node
                if self.head == self.tail:

                    self.head = None
                    self.tail = None
                    self.current = None

                # hapus head
                elif current == self.head:

                    self.head = current.next
                    self.tail.next = self.head

                    if self.current == current:
                        self.current = self.head

                # hapus tail
                elif current == self.tail:

                    previous.next = self.head
                    self.tail = previous

                    if self.current == current:
                        self.current = self.head

                else:

                    previous.next = current.next

                    if self.current == current:
                        self.current = current.next

                self.size -= 1

                return True

            previous = current
            current = current.next

            if current == self.head:
                break

        return False

    # ======================================
    # NEXT
    # ======================================

    def next(self):

        if self.is_empty():

            return None

        data = self.current.data

        self.current = self.current.next

        return data

    # ======================================
    # CURRENT
    # ======================================

    def current_data(self):

        if self.current:

            return self.current.data

        return None

    # ======================================
    # RESET
    # ======================================

    def reset(self):

        self.current = self.head

    # ======================================
    # DISPLAY
    # ======================================

    def display(self):

        if self.is_empty():

            print("Data kosong.")

            return

        current = self.head

        while True:

            print(current.data)

            current = current.next

            if current == self.head:
                break

    # ======================================
    # TO LIST
    # ======================================

    def to_list(self):

        result = []

        if self.is_empty():

            return result

        current = self.head

        while True:

            result.append(current.data)

            current = current.next

            if current == self.head:
                break

        return result

    # ======================================
    # CLEAR
    # ======================================

    def clear(self):

        self.head = None
        self.tail = None
        self.current = None
        self.size = 0

    # ======================================
    # ITERATOR
    # ======================================

    def __iter__(self):

        if self.is_empty():

            return

        current = self.head

        while True:

            yield current.data

            current = current.next

            if current == self.head:
                break

    # ======================================

    def __len__(self):

        return self.size
