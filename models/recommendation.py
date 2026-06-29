"""
=========================================
File : recommendation.py
=========================================
"""

from dataclasses import dataclass, field
from datetime import datetime

from models.book import Book


@dataclass
class Recommendation:

    recommendation_id: int

    book: Book

    created_at: str = field(
        default_factory=lambda: datetime.now().strftime("%d-%m-%Y %H:%M:%S")
    )

    def to_dict(self):

        return {
            "recommendation_id": self.recommendation_id,
            "book_id": self.book.book_id,
            "created_at": self.created_at,
        }

    def __str__(self):

        return f"[Rekomendasi {self.recommendation_id}] " f"{self.book.title}"
