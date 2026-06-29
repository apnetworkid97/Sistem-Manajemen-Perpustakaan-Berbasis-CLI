"""
====================================================
File : sorting_service.py
Project : Library Management System

Sorting Service

Menggunakan:
- Bubble Sort
- Selection Sort
- Insertion Sort
- Merge Sort
- Shell Sort

====================================================
"""

from algorithms.bubble_sort import BubbleSort
from algorithms.selection_sort import SelectionSort
from algorithms.insertion_sort import InsertionSort
from algorithms.merge_sort import MergeSort
from algorithms.shell_sort import ShellSort


class SortingService:

    def __init__(self, inventory_service):

        self.inventory = inventory_service

        self.algorithms = {
            "bubble": BubbleSort,
            "selection": SelectionSort,
            "insertion": InsertionSort,
            "merge": MergeSort,
            "shell": ShellSort,
        }

    # ============================================
    # Generic Sorting
    # ============================================

    def sort(self, algorithm, key):

        books = self.inventory.books.to_list()

        algorithm = algorithm.lower()

        if algorithm not in self.algorithms:

            raise ValueError("Pengurutan tidak tersedia.")

        return self.algorithms[algorithm].sort(books, key=key)

    # ============================================
    # Sort Berdasarkan ID
    # ============================================

    def sort_by_id(self, algorithm="merge"):

        return self.sort(algorithm, key=lambda book: book.book_id)

    # ============================================
    # Sort Berdasarkan Judul
    # ============================================

    def sort_by_title(self, algorithm="merge"):

        return self.sort(algorithm, key=lambda book: book.title.lower())

    # ============================================
    # Sort Berdasarkan Author
    # ============================================

    def sort_by_author(self, algorithm="merge"):

        return self.sort(algorithm, key=lambda book: book.author.lower())

    # ============================================
    # Sort Berdasarkan Tahun
    # ============================================

    def sort_by_year(self, algorithm="merge"):

        return self.sort(algorithm, key=lambda book: book.year)

    # ============================================
    # Sort Berdasarkan Stock
    # ============================================

    def sort_by_stock(self, algorithm="merge"):

        return self.sort(algorithm, key=lambda book: book.stock)

    # ============================================
    # Daftar Algoritma
    # ============================================

    def available_algorithms(self):

        return list(self.algorithms.keys())
