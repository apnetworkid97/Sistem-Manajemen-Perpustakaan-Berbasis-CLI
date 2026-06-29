from menus.base_menu import BaseMenu
from menus.favorite_menu import FavoriteMenu
from menus.inventory_menu import InventoryMenu
from menus.loan_menu import LoanMenu
from menus.recommendation_menu import RecommendationMenu
from menus.report_menu import ReportMenu
from menus.search_menu import SearchMenu
from menus.sorting_menu import SortingMenu


class MainMenu(BaseMenu):

    def __init__(self, context):

        self.context = context

    @staticmethod
    def show():

        BaseMenu.title("Sistem Manajemen Perpustakaan")

        print("1. Inventaris Buku")

        print("2. Peminjaman")

        print("3. Favorit")

        print("4. Rekomendasi")

        print("5. Pencarian")

        print("6. Pengurutan")

        print("7. Laporan")

        print("0. Keluar")

        print()

        return input("Pilih menu : ")

    def run(self):

        while True:
            choice = self.show()

            if choice == "1":
                self.run_inventory_menu()
            elif choice == "2":
                self.run_loan_menu()
            elif choice == "3":
                self.run_favorite_menu()
            elif choice == "4":
                self.run_recommendation_menu()
            elif choice == "5":
                self.run_search_menu()
            elif choice == "6":
                self.run_sorting_menu()
            elif choice == "7":
                self.run_report_menu()
            elif choice == "0":
                break
            else:
                self.error("Menu tidak valid.")
                self.pause()

    def run_inventory_menu(self):

        while True:
            choice = InventoryMenu.show()

            try:
                if choice == "1":
                    book_id = self.input_positive_int("ID Buku: ")
                    title = self.input_string("Judul: ")
                    author = self.input_string("Penulis: ")
                    category = self.input_string("Kategori: ")
                    year = self.input_positive_int("Tahun: ")
                    stock = self.input_positive_int("Stok: ")
                    self.context.inventory.add_book(book_id, title, author, category, year, stock)
                    self.success("Buku berhasil ditambahkan.")
                    self.pause()
                elif choice == "2":
                    book_id = self.input_positive_int("ID Buku: ")
                    if self.context.inventory.remove_book(book_id):
                        self.success("Buku berhasil dihapus.")
                    else:
                        self.error("Buku tidak ditemukan.")
                    self.pause()
                elif choice == "3":
                    book_id = self.input_positive_int("ID Buku: ")
                    book = self.context.inventory.get_book_by_id(book_id)
                    if book is None:
                        self.error("Buku tidak ditemukan.")
                    else:
                        title = input(f"Judul [{book.title}]: ").strip() or book.title
                        author = input(f"Penulis [{book.author}]: ").strip() or book.author
                        category = input(f"Kategori [{book.category}]: ").strip() or book.category
                        year_input = input(f"Tahun [{book.year}]: ").strip()
                        stock_input = input(f"Stok [{book.stock}]: ").strip()
                        self.context.inventory.update_book(
                            book_id,
                            title=title,
                            author=author,
                            category=category,
                            year=int(year_input) if year_input else book.year,
                            stock=int(stock_input) if stock_input else book.stock,
                        )
                        self.success("Buku berhasil diperbarui.")
                    self.pause()
                elif choice == "4":
                    self.title("DAFTAR BUKU")
                    self.print_books(self.context.inventory.list_books())
                    self.pause()
                elif choice == "5":
                    book_id = self.input_positive_int("ID Buku: ")
                    book = self.context.inventory.get_book_by_id(book_id)
                    self.title("HASIL PENCARIAN")
                    self.print_books([book] if book else [])
                    self.pause()
                elif choice == "0":
                    break
                else:
                    self.error("Menu tidak valid.")
                    self.pause()
            except ValueError as error:
                self.error(str(error))
                self.pause()

    def run_loan_menu(self):

        while True:
            choice = LoanMenu.show()

            try:
                if choice == "1":
                    book_id = self.input_positive_int("ID Buku: ")
                    borrower = self.input_string("Nama Peminjam: ")
                    transaction = self.context.loan.borrow_book(book_id, borrower)
                    self.success(f"Peminjaman berhasil. ID transaksi: {transaction.transaction_id}")
                    self.pause()
                elif choice == "2":
                    transaction_id = self.input_positive_int("ID Transaksi: ")
                    self.context.loan.return_book(transaction_id)
                    self.success("Buku berhasil dikembalikan.")
                    self.pause()
                elif choice == "3":
                    self.title("ANTREAN PEMINJAMAN")
                    queue_items = self.context.loan.loan_queue.to_list()
                    if not queue_items:
                        self.info("Antrean kosong.")
                    else:
                        for item in queue_items:
                            print(item)
                    self.pause()
                elif choice == "4":
                    transaction = self.context.loan.process_queue()
                    if transaction is None:
                        self.info("Antrean kosong.")
                    else:
                        self.success(f"Antrean diproses: {transaction}")
                    self.pause()
                elif choice == "0":
                    break
                else:
                    self.error("Menu tidak valid.")
                    self.pause()
            except ValueError as error:
                self.error(str(error))
                self.pause()

    def run_favorite_menu(self):

        while True:
            choice = FavoriteMenu.show()

            try:
                if choice == "1":
                    book_id = self.input_positive_int("ID Buku: ")
                    self.context.favorite.add_favorite(book_id)
                    self.success("Favorit berhasil ditambahkan.")
                    self.pause()
                elif choice == "2":
                    book_id = self.input_positive_int("ID Buku: ")
                    if self.context.favorite.remove_favorite(book_id):
                        self.success("Favorit berhasil dihapus.")
                    else:
                        self.error("Favorit tidak ditemukan.")
                    self.pause()
                elif choice == "3":
                    favorite = self.context.favorite.next_favorite()
                    if favorite is None:
                        self.info("Belum ada favorit.")
                    else:
                        print(favorite)
                    self.pause()
                elif choice == "4":
                    self.title("DAFTAR FAVORIT")
                    self.context.favorite.display()
                    self.pause()
                elif choice == "5":
                    self.context.favorite.reset()
                    self.success("Penunjuk favorit diatur ulang.")
                    self.pause()
                elif choice == "0":
                    break
                else:
                    self.error("Menu tidak valid.")
                    self.pause()
            except ValueError as error:
                self.error(str(error))
                self.pause()

    def run_recommendation_menu(self):

        while True:
            choice = RecommendationMenu.show()

            try:
                if choice == "1":
                    book_id = self.input_positive_int("ID Buku: ")
                    self.context.recommendation.add_recommendation(book_id)
                    self.success("Rekomendasi berhasil ditambahkan.")
                    self.pause()
                elif choice == "2":
                    book_id = self.input_positive_int("ID Buku: ")
                    if self.context.recommendation.remove_recommendation(book_id):
                        self.success("Rekomendasi berhasil dihapus.")
                    else:
                        self.error("Rekomendasi tidak ditemukan.")
                    self.pause()
                elif choice == "3":
                    recommendation = self.context.recommendation.next()
                    if recommendation is None:
                        self.info("Belum ada rekomendasi.")
                    else:
                        print(recommendation)
                    self.pause()
                elif choice == "4":
                    recommendation = self.context.recommendation.previous()
                    if recommendation is None:
                        self.info("Belum ada rekomendasi.")
                    else:
                        print(recommendation)
                    self.pause()
                elif choice == "5":
                    self.title("DAFTAR REKOMENDASI")
                    self.context.recommendation.display()
                    self.pause()
                elif choice == "6":
                    self.context.recommendation.reset()
                    self.success("Penunjuk rekomendasi diatur ulang.")
                    self.pause()
                elif choice == "0":
                    break
                else:
                    self.error("Menu tidak valid.")
                    self.pause()
            except ValueError as error:
                self.error(str(error))
                self.pause()

    def run_search_menu(self):

        while True:
            choice = SearchMenu.show()

            if choice == "1":
                book_id = self.input_positive_int("ID Buku: ")
                book = self.context.search.search_by_id(book_id)
                self.title("HASIL PENCARIAN")
                self.print_books([book] if book else [])
                self.pause()
            elif choice == "2":
                title = self.input_string("Judul: ")
                book = self.context.search.search_by_title(title)
                self.title("HASIL PENCARIAN")
                self.print_books([book] if book else [])
                self.pause()
            elif choice == "3":
                author = self.input_string("Penulis: ")
                self.title("HASIL PENCARIAN")
                self.print_books(self.context.search.search_by_author(author))
                self.pause()
            elif choice == "4":
                category = self.input_string("Kategori: ")
                self.title("HASIL PENCARIAN")
                self.print_books(self.context.search.search_by_category(category))
                self.pause()
            elif choice == "5":
                self.title("BUKU STOK HABIS")
                self.print_books(self.context.search.search_out_of_stock())
                self.pause()
            elif choice == "0":
                break
            else:
                self.error("Menu tidak valid.")
                self.pause()

    def run_sorting_menu(self):

        algorithm_map = {
            "1": "bubble",
            "2": "selection",
            "3": "insertion",
            "4": "merge",
            "5": "shell",
        }

        while True:
            choice = SortingMenu.show()

            if choice == "0":
                break

            algorithm = algorithm_map.get(choice)

            if algorithm is None:
                self.error("Menu tidak valid.")
                self.pause()
                continue

            self.title(f"PENGURUTAN BUKU - {algorithm.upper()}")
            self.print_books(self.context.sorting.sort_by_title(algorithm))
            self.pause()

    def run_report_menu(self):

        while True:
            choice = ReportMenu.show()

            if choice == "1":
                self.title("LAPORAN")
                self.context.report.display()
                self.pause()
            elif choice == "2":
                self.info(f"Total buku: {self.context.report.total_books()}")
                self.pause()
            elif choice == "3":
                self.info(f"Total stok: {self.context.report.total_stock()}")
                self.pause()
            elif choice == "4":
                self.info(f"Total dipinjam: {self.context.report.borrowed_books()}")
                self.pause()
            elif choice == "5":
                self.title("BUKU STOK HABIS")
                self.print_books(self.context.report.out_of_stock())
                self.pause()
            elif choice == "6":
                book = self.context.report.most_stock()
                self.title("BUKU STOK TERBANYAK")
                self.print_books([book] if book else [])
                self.pause()
            elif choice == "7":
                book = self.context.report.least_stock()
                self.title("BUKU STOK TERKECIL")
                self.print_books([book] if book else [])
                self.pause()
            elif choice == "0":
                break
            else:
                self.error("Menu tidak valid.")
                self.pause()
