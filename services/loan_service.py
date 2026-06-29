"""
=========================================
Loan Service

Mengelola proses peminjaman dan pengembalian buku.

=========================================
"""

from datetime import datetime

from models import Transaction, Activity
from data_structures.queue import Queue
from data_structures.single_linked_list import SingleLinkedList
from data_structures.binary_search_tree import BinarySearchTree


class LoanService:

    def __init__(self, inventory_service):

        # Referensi ke InventoryService
        self.inventory = inventory_service

        # Queue peminjam yang sedang menunggu (FIFO)
        self.loan_queue = Queue[Transaction]()

        # Riwayat seluruh transaksi
        self.transactions = SingleLinkedList[Transaction]()

        # Index transaksi berdasarkan transaction_id
        self.transaction_index = BinarySearchTree(key=lambda trx: trx.transaction_id)

        # Auto increment ID transaksi
        self.next_transaction_id = 1

    def borrow_book(self, book_id, borrower):

        book = self.inventory.get_book_by_id(book_id)

        if book is None:
            raise ValueError("Buku tidak ditemukan.")

        if not book.borrow():
            raise ValueError("Stok buku habis.")

        transaction = Transaction(
            transaction_id=self.next_transaction_id,
            book=book,
            borrower=borrower,
            borrow_date=datetime.now().strftime("%d-%m-%Y %H:%M:%S"),
            status="BORROWED",
        )

        self.transactions.insert_last(transaction)
        self.transaction_index.insert(transaction)
        self.loan_queue.enqueue(transaction)
        self.inventory.history.insert_last(
            Activity("PINJAM BUKU", f"{borrower} meminjam {book.title}")
        )
        self.next_transaction_id += 1

        return transaction

    def return_book(self, transaction_id):

        transaction = self.transaction_index.search(transaction_id)

        if transaction is None:
            raise ValueError("Transaksi tidak ditemukan.")

        if transaction.status == "RETURNED":
            raise ValueError("Buku sudah dikembalikan.")

        transaction.book.return_book()
        transaction.status = "RETURNED"
        self.inventory.history.insert_last(
            Activity("KEMBALIKAN BUKU", f"{transaction.borrower} mengembalikan {transaction.book.title}")
        )

        return transaction

    def process_queue(self):

        return self.loan_queue.dequeue()

    def total_queue(self):

        return len(self.loan_queue)

    def get_transaction_by_id(self, transaction_id):

        return self.transaction_index.search(transaction_id)

    def save(self, storage):

        storage.save("transactions.json", [transaction.to_dict() for transaction in self.transactions])

    def load(self, storage):

        self.transactions.clear()
        self.transaction_index.clear()
        self.loan_queue.clear()
        self.next_transaction_id = 1

        max_transaction_id = 0

        for item in storage.load("transactions.json"):
            book = self.inventory.get_book_by_id(item["book_id"])

            if book is None:
                continue

            transaction = Transaction(
                transaction_id=item["transaction_id"],
                book=book,
                borrower=item["borrower"],
                borrow_date=item["borrow_date"],
                status=item.get("status", "BORROWED"),
            )

            self.transactions.insert_last(transaction)
            self.transaction_index.insert(transaction)

            if transaction.status == "BORROWED":
                self.loan_queue.enqueue(transaction)

            max_transaction_id = max(max_transaction_id, transaction.transaction_id)

        self.next_transaction_id = max_transaction_id + 1
