"""
====================================================
File : report_service.py
Project : Library Management System

Report Service

Menghasilkan laporan statistik perpustakaan.

====================================================
"""


class ReportService:

    def __init__(
        self, inventory_service, loan_service, favorite_service, recommendation_service
    ):

        self.inventory = inventory_service

        self.loan = loan_service

        self.favorite = favorite_service

        self.recommendation = recommendation_service

    # ==================================================
    # Total Buku
    # ==================================================

    def total_books(self):

        return self.inventory.total_books()

    # ==================================================
    # Total Stock
    # ==================================================

    def total_stock(self):

        total = 0

        for book in self.inventory.books:

            total += book.stock

        return total

    # ==================================================
    # Total Buku Dipinjam
    # ==================================================

    def borrowed_books(self):

        total = 0

        for trx in self.loan.transactions:

            if trx.status == "BORROWED":

                total += 1

        return total

    # ==================================================
    # Total Favorite
    # ==================================================

    def total_favorites(self):

        return self.favorite.total()

    # ==================================================
    # Total Recommendation
    # ==================================================

    def total_recommendations(self):

        return self.recommendation.total()

    # ==================================================
    # Total History
    # ==================================================

    def total_history(self):

        return len(self.inventory.history)

    # ==================================================
    # Total Queue
    # ==================================================

    def total_queue(self):

        return self.loan.total_queue()

    # ==================================================
    # Buku Habis
    # ==================================================

    def out_of_stock(self):

        books = []

        for book in self.inventory.books:

            if book.stock == 0:

                books.append(book)

        return books

    # ==================================================
    # Buku Dengan Stock Terbanyak
    # ==================================================

    def most_stock(self):

        books = self.inventory.books.to_list()

        if not books:

            return None

        return max(books, key=lambda b: b.stock)

    # ==================================================
    # Buku Dengan Stock Paling Sedikit
    # ==================================================

    def least_stock(self):

        books = self.inventory.books.to_list()

        if not books:

            return None

        return min(books, key=lambda b: b.stock)

    # ==================================================
    # Generate Report
    # ==================================================

    def generate(self):

        report = {
            "Total Buku": self.total_books(),
            "Total Stok": self.total_stock(),
            "Total Dipinjam": self.borrowed_books(),
            "Total Favorit": self.total_favorites(),
            "Total Rekomendasi": self.total_recommendations(),
            "Total Riwayat": self.total_history(),
            "Total Antrean": self.total_queue(),
        }

        return report

    # ==================================================
    # Display Report
    # ==================================================

    def display(self):

        report = self.generate()

        print("=" * 45)

        print("      Laporan Manajemen Perpustakaan")

        print("=" * 45)

        for key, value in report.items():

            print(f"{key:<20}: {value}")

        print("=" * 45)
