"""
==============================================
Loan Menu
==============================================
"""

from menus.base_menu import BaseMenu


class LoanMenu(BaseMenu):

    @staticmethod
    def show():

        BaseMenu.title("MENU PEMINJAMAN")

        print("1. Pinjam Buku")
        print("2. Kembalikan Buku")
        print("3. Lihat Antrean")
        print("4. Proses Antrean")
        print("0. Kembali")
        print()

        return input("Pilih menu: ")
