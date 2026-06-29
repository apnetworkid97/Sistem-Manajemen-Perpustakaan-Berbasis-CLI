"""
==============================================
Report Menu
==============================================
"""

from menus.base_menu import BaseMenu


class ReportMenu(BaseMenu):

    @staticmethod
    def show():

        BaseMenu.title("MENU LAPORAN")

        print("1. Tampilkan Laporan")
        print("2. Total Buku")
        print("3. Total Stok")
        print("4. Buku Dipinjam")
        print("5. Buku Stok Habis")
        print("6. Buku Stok Terbanyak")
        print("7. Buku Stok Terkecil")
        print("0. Kembali")
        print()

        return input("Pilih menu: ")
