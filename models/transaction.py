"""
=========================================
File : transaction.py
=========================================
"""

from dataclasses import dataclass
from datetime import datetime
from models.book import Book


@dataclass
class Transaction:

    transaction_id: int

    book: Book

    borrower: str

    borrow_date: str

    status: str = "BORROWED"

    def to_dict(self):

        return {
            "transaction_id": self.transaction_id,
            "book_id": self.book.book_id,
            "borrower": self.borrower,
            "borrow_date": self.borrow_date,
            "status": self.status,
        }

    @classmethod
    def create(cls, transaction_id, book, borrower):

        return cls(
            transaction_id=transaction_id,
            book=book,
            borrower=borrower,
            borrow_date=datetime.now().strftime("%d-%m-%Y %H:%M:%S"),
        )

    def __str__(self):

        status_text = {
            "BORROWED": "Dipinjam",
            "RETURNED": "Dikembalikan",
        }.get(self.status, self.status)

        return (
            f"{self.transaction_id} | "
            f"{self.book.title} | "
            f"{self.borrower} | "
            f"{status_text}"
        )
