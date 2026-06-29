"""
=========================================
Inventory Service

Mengelola seluruh inventaris buku.

=========================================
"""

from models import Book, Activity

from data_structures.single_linked_list import SingleLinkedList
from data_structures.double_linked_list import DoubleLinkedList
from data_structures.binary_search_tree import BinarySearchTree


class InventoryService:

    def __init__(self):

        # data utama
        self.books = SingleLinkedList[Book]()

        # index cepat
        self.book_index = BinarySearchTree(key=lambda book: book.book_id)

        # history
        self.history = DoubleLinkedList[Activity]()

    # =====================================

    def add_book(self, book_id, title, author, category, year, stock):

        # cek duplicate ID

        if self.book_index.search(book_id):

            raise ValueError(f"ID buku {book_id} sudah digunakan.")

        book = Book(book_id, title, author, category, year, stock)

        self.books.insert_last(book)

        self.book_index.insert(book)

        self.history.insert_last(Activity("TAMBAH BUKU", f"{title} berhasil ditambahkan."))

        return book

    def get_book_by_id(self, book_id):

        return self.book_index.search(book_id)

    def remove_book(self, book_id):

        book = self.get_book_by_id(book_id)

        if book is None:
            return False

        removed = self.books.remove(lambda item: item.book_id == book_id)

        if not removed:
            return False

        self._rebuild_index()
        self.history.insert_last(Activity("HAPUS BUKU", f"{book.title} berhasil dihapus."))

        return True

    def update_book(self, book_id, title=None, author=None, category=None, year=None, stock=None):

        book = self.get_book_by_id(book_id)

        if book is None:
            return False

        if title is not None:
            book.title = title
        if author is not None:
            book.author = author
        if category is not None:
            book.category = category
        if year is not None:
            book.year = year
        if stock is not None:
            book.stock = stock

        self._rebuild_index()
        self.history.insert_last(Activity("UBAH BUKU", f"{book.title} berhasil diperbarui."))

        return True

    def total_books(self):

        return len(self.books)

    def list_books(self):

        return self.books.to_list()

    def save(self, storage):

        storage.save("books.json", [book.to_dict() for book in self.books])

    def load(self, storage):

        self.books.clear()
        self.book_index.clear()

        for item in storage.load("books.json"):
            book = Book.from_dict(item)
            self.books.insert_last(book)
            self.book_index.insert(book)

    def _rebuild_index(self):

        self.book_index.clear()

        for book in self.books:
            self.book_index.insert(book)
