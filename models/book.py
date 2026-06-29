"""
=========================================
File    : book.py
Project : Library Management System

Model data buku.

Author  : Aditya
=========================================
"""

from dataclasses import dataclass


@dataclass
class Book:
    """
    Model data buku.
    """

    book_id: int
    title: str
    author: str
    category: str
    year: int
    stock: int

    @property
    def available(self) -> bool:
        """
        Mengecek apakah stok buku masih tersedia.
        """
        return self.stock > 0

    # ==========================================
    # Borrow
    # ==========================================

    def borrow(self) -> bool:

        if self.stock <= 0:
            return False

        self.stock -= 1

        return True

    # ==========================================
    # Return
    # ==========================================

    def return_book(self):

        self.stock += 1

    # ==========================================
    # Convert to Dictionary
    # ==========================================

    def to_dict(self):

        return {
            "book_id": self.book_id,
            "title": self.title,
            "author": self.author,
            "category": self.category,
            "year": self.year,
            "stock": self.stock,
        }

    # ==========================================
    # Create From Dictionary
    # ==========================================

    @classmethod
    def from_dict(cls, data):

        return cls(
            book_id=data["book_id"],
            title=data["title"],
            author=data["author"],
            category=data["category"],
            year=data["year"],
            stock=data["stock"],
        )

    # ==========================================
    # Display
    # ==========================================

    def __str__(self):

        return (
            f"[{self.book_id}] "
            f"{self.title} | "
            f"{self.author} | "
            f"{self.category} | "
            f"{self.year} | "
            f"Stok : {self.stock}"
        )
