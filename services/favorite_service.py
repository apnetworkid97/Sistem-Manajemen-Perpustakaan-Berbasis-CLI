"""
====================================================
File : favorite_service.py
Project : Library Management System

Service untuk mengelola daftar buku favorit.

Menggunakan:
- Circular Single Linked List
- Inventory Service
- History Activity

====================================================
"""

from models import Favorite, Activity
from data_structures.circular_single_linked_list import CircularSingleLinkedList


class FavoriteService:

    def __init__(self, inventory_service):

        # Referensi ke InventoryService
        self.inventory = inventory_service

        # Circular Linked List Favorite
        self.favorites = CircularSingleLinkedList[Favorite]()

        # Auto Increment ID
        self.next_favorite_id = 1

    # ==================================================
    # Tambah Favorite
    # ==================================================

    def add_favorite(self, book_id):

        book = self.inventory.get_book_by_id(book_id)

        if book is None:
            raise ValueError("Buku tidak ditemukan.")

        # Cek apakah sudah ada
        if self.favorites.exists(lambda fav: fav.book.book_id == book_id):
            raise ValueError("Buku sudah ada di daftar favorit.")

        favorite = Favorite(self.next_favorite_id, book)

        self.favorites.append(favorite)

        self.inventory.history.insert_last(
            Activity("TAMBAH FAVORIT", f"{book.title} ditambahkan ke favorit")
        )

        self.next_favorite_id += 1

        return favorite

    # ==================================================
    # Hapus Favorite
    # ==================================================

    def remove_favorite(self, book_id):

        removed = self.favorites.remove(lambda fav: fav.book.book_id == book_id)

        if removed:

            self.inventory.history.insert_last(
                Activity("HAPUS FAVORIT", f"ID buku {book_id} dihapus dari favorit")
            )

        return removed

    # ==================================================
    # Favorite Selanjutnya
    # ==================================================

    def next_favorite(self):

        return self.favorites.next()

    # ==================================================
    # Favorite Saat Ini
    # ==================================================

    def current_favorite(self):

        return self.favorites.current_data()

    # ==================================================
    # Reset Pointer
    # ==================================================

    def reset(self):

        self.favorites.reset()

    # ==================================================
    # Cari Favorite
    # ==================================================

    def get_favorite(self, book_id):

        return self.favorites.find(lambda fav: fav.book.book_id == book_id)

    # ==================================================
    # Cek Favorite
    # ==================================================

    def is_favorite(self, book_id):

        return self.favorites.exists(lambda fav: fav.book.book_id == book_id)

    # ==================================================
    # Display
    # ==================================================

    def display(self):

        self.favorites.display()

    # ==================================================
    # To List
    # ==================================================

    def to_list(self):

        return self.favorites.to_list()

    # ==================================================
    # Total Favorite
    # ==================================================

    def total(self):

        return len(self.favorites)

    # ==================================================
    # Clear
    # ==================================================

    def clear(self):

        self.favorites.clear()

        self.inventory.history.insert_last(
            Activity("HAPUS SEMUA FAVORIT", "Semua data favorit dihapus")
        )

    def save(self, storage):

        storage.save("favorites.json", [favorite.to_dict() for favorite in self.favorites])

    def load(self, storage):

        self.favorites.clear()
        self.next_favorite_id = 1

        max_favorite_id = 0

        for item in storage.load("favorites.json"):
            book = self.inventory.get_book_by_id(item["book_id"])

            if book is None:
                continue

            favorite = Favorite(
                favorite_id=item["favorite_id"],
                book=book,
                created_at=item.get("created_at"),
            )
            self.favorites.append(favorite)
            max_favorite_id = max(max_favorite_id, favorite.favorite_id)

        self.next_favorite_id = max_favorite_id + 1
