"""
=========================================
File : favorite.py
=========================================
"""

from dataclasses import dataclass, field
from datetime import datetime

from models.book import Book


@dataclass
class Favorite:

    favorite_id: int

    book: Book

    created_at: str = field(
        default_factory=lambda: datetime.now().strftime("%d-%m-%Y %H:%M:%S")
    )

    def to_dict(self):

        return {
            "favorite_id": self.favorite_id,
            "book_id": self.book.book_id,
            "created_at": self.created_at,
        }

    def __str__(self):

        return f"[Favorit {self.favorite_id}] " f"{self.book.title}"
