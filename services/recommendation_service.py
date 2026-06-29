"""
====================================================
File : recommendation_service.py
Project : Library Management System

Service untuk mengelola rekomendasi buku.

Menggunakan:
- Circular Double Linked List
- Inventory Service
- History Activity

====================================================
"""

from models import Recommendation, Activity
from data_structures.circular_double_linked_list import CircularDoubleLinkedList


class RecommendationService:

    def __init__(self, inventory_service):

        self.inventory = inventory_service

        self.recommendations = CircularDoubleLinkedList[Recommendation]()

        self.next_recommendation_id = 1

    # ==================================================
    # Tambah Recommendation
    # ==================================================

    def add_recommendation(self, book_id):

        book = self.inventory.get_book_by_id(book_id)

        if book is None:

            raise ValueError("Buku tidak ditemukan.")

        if self.recommendations.exists(lambda rec: rec.book.book_id == book_id):

            raise ValueError("Buku sudah ada di daftar rekomendasi.")

        recommendation = Recommendation(self.next_recommendation_id, book)

        self.recommendations.append(recommendation)

        self.inventory.history.insert_last(
            Activity("TAMBAH REKOMENDASI", f"{book.title} ditambahkan")
        )

        self.next_recommendation_id += 1

        return recommendation

    # ==================================================
    # Hapus Recommendation
    # ==================================================

    def remove_recommendation(self, book_id):

        removed = self.recommendations.remove(lambda rec: rec.book.book_id == book_id)

        if removed:

            self.inventory.history.insert_last(
                Activity("HAPUS REKOMENDASI", f"ID buku {book_id}")
            )

        return removed

    # ==================================================
    # Recommendation Selanjutnya
    # ==================================================

    def next(self):

        return self.recommendations.next()

    # ==================================================
    # Recommendation Sebelumnya
    # ==================================================

    def previous(self):

        return self.recommendations.previous()

    # ==================================================
    # Recommendation Saat Ini
    # ==================================================

    def current(self):

        return self.recommendations.current_data()

    # ==================================================
    # Reset Pointer
    # ==================================================

    def reset(self):

        self.recommendations.reset()

    # ==================================================
    # Cari Recommendation
    # ==================================================

    def get_recommendation(self, book_id):

        return self.recommendations.find(lambda rec: rec.book.book_id == book_id)

    # ==================================================
    # Cek Recommendation
    # ==================================================

    def exists(self, book_id):

        return self.recommendations.exists(lambda rec: rec.book.book_id == book_id)

    # ==================================================
    # Display
    # ==================================================

    def display(self):

        self.recommendations.display()

    # ==================================================
    # To List
    # ==================================================

    def to_list(self):

        return self.recommendations.to_list()

    # ==================================================
    # Total Recommendation
    # ==================================================

    def total(self):

        return len(self.recommendations)

    # ==================================================
    # Clear
    # ==================================================

    def clear(self):

        self.recommendations.clear()

        self.inventory.history.insert_last(
            Activity("HAPUS SEMUA REKOMENDASI", "Semua rekomendasi dihapus")
        )

    def save(self, storage):

        storage.save(
            "recommendations.json",
            [recommendation.to_dict() for recommendation in self.recommendations],
        )

    def load(self, storage):

        self.recommendations.clear()
        self.next_recommendation_id = 1

        max_recommendation_id = 0

        for item in storage.load("recommendations.json"):
            book = self.inventory.get_book_by_id(item["book_id"])

            if book is None:
                continue

            recommendation = Recommendation(
                recommendation_id=item["recommendation_id"],
                book=book,
                created_at=item.get("created_at"),
            )
            self.recommendations.append(recommendation)
            max_recommendation_id = max(max_recommendation_id, recommendation.recommendation_id)

        self.next_recommendation_id = max_recommendation_id + 1
