"""
====================================================
File : search_service.py
Project : Library Management System

Service pencarian buku.

Menggunakan:
- Binary Search Tree
- Linear Search
====================================================
"""

from algorithms.linear_search import LinearSearch
from algorithms.binary_search import BinarySearch


class SearchService:

    def __init__(self, inventory_service):

        self.inventory = inventory_service

    # ==================================================
    # Cari berdasarkan ID (BST)
    # ==================================================

    def search_by_id(self, book_id):

        return self.inventory.get_book_by_id(book_id)

    # ==================================================
    # Cari berdasarkan Judul (Linear Search)
    # ==================================================

    def search_by_title(self, title):

        books = self.inventory.books.to_list()

        index = LinearSearch.search(books, title.lower(), key=lambda b: b.title.lower())

        if index == -1:

            return None

        return books[index]

    # ==================================================
    # Cari berdasarkan Author
    # ==================================================

    def search_by_author(self, author):

        books = self.inventory.books.to_list()

        result = []

        for book in books:

            if book.author.lower() == author.lower():

                result.append(book)

        return result

    # ==================================================
    # Cari berdasarkan Kategori
    # ==================================================

    def search_by_category(self, category):

        books = self.inventory.books.to_list()

        result = []

        for book in books:

            if book.category.lower() == category.lower():

                result.append(book)

        return result

    # ==================================================
    # Cari Semua Buku yang Stoknya Kosong
    # ==================================================

    def search_out_of_stock(self):

        books = self.inventory.books.to_list()

        result = []

        for book in books:

            if book.stock == 0:

                result.append(book)

        return result

    # ==================================================
    # Binary Search pada List yang Sudah Diurutkan
    # ==================================================

    def binary_search_by_id(self, book_id):

        books = sorted(self.inventory.books.to_list(), key=lambda b: b.book_id)

        index = BinarySearch.search(books, book_id, key=lambda b: b.book_id)

        if index == -1:

            return None

        return books[index]
