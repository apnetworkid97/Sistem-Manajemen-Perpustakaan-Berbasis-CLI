from __future__ import annotations

from typing import Callable, Generic, Optional, TypeVar

from data_structures.double_node import DoubleNode

T = TypeVar("T")


class CircularDoubleLinkedList(Generic[T]):
    """
    Circular Doubly Linked List

    Digunakan untuk sistem rekomendasi buku.
    """

    def __init__(self):

        self.head = None
        self.tail = None
        self.current = None
        self.size = 0

    # =====================
    # Kosong?
    # =====================

    def is_empty(self):

        return self.head is None

    # =====================
    # Tambah rekomendasi
    # =====================

    def append(self, data: T):

        node = DoubleNode(data)

        if self.is_empty():

            self.head = node
            self.tail = node

            node.next = node
            node.prev = node

            self.current = node

        else:

            node.prev = self.tail
            node.next = self.head

            self.tail.next = node
            self.head.prev = node

            self.tail = node

        self.size += 1

    # =====================
    # Next Recommendation
    # =====================

    def next(self):

        if self.is_empty():

            return None

        data = self.current.data

        self.current = self.current.next

        return data

    # =====================
    # Previous Recommendation
    # =====================

    def previous(self):

        if self.is_empty():

            return None

        data = self.current.data

        self.current = self.current.prev

        return data

    # =====================
    # Display
    # =====================

    def display(self):

        if self.is_empty():

            print("Tidak ada rekomendasi.")

            return

        current = self.head

        print("\n===== REKOMENDASI =====\n")

        while True:

            print(current.data)

            current = current.next

            if current == self.head:
                break

    # =====================
    # Count
    # =====================

    def count(self):

        return self.size

    def find(self, predicate: Callable[[T], bool]) -> Optional[T]:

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

    def exists(self, predicate: Callable[[T], bool]) -> bool:

        return self.find(predicate) is not None

    def remove(self, predicate: Callable[[T], bool]) -> bool:

        if self.is_empty():
            return False

        current = self.head

        while True:
            if predicate(current.data):
                if self.head == self.tail:
                    self.head = None
                    self.tail = None
                    self.current = None
                else:
                    current.prev.next = current.next
                    current.next.prev = current.prev

                    if current == self.head:
                        self.head = current.next

                    if current == self.tail:
                        self.tail = current.prev

                    if self.current == current:
                        self.current = current.next

                self.size -= 1
                return True

            current = current.next

            if current == self.head:
                break

        return False

    def current_data(self) -> Optional[T]:

        if self.current is None:
            return None

        return self.current.data

    def reset(self):

        self.current = self.head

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

    def clear(self):

        self.head = None
        self.tail = None
        self.current = None
        self.size = 0

    def __iter__(self):

        if self.is_empty():
            return

        current = self.head

        while True:
            yield current.data
            current = current.next

            if current == self.head:
                break

    def __len__(self):

        return self.size
