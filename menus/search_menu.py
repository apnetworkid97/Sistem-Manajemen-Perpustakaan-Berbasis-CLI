"""
==============================================
Search Menu
==============================================
"""

from menus.base_menu import BaseMenu


class SearchMenu(BaseMenu):

    @staticmethod
    def show():

        BaseMenu.title("MENU PENCARIAN")

        print("1. Cari berdasarkan ID")
        print("2. Cari berdasarkan Judul")
        print("3. Cari berdasarkan Penulis")
        print("4. Cari berdasarkan Kategori")
        print("5. Cari Buku Stok Habis")
        print("0. Kembali")
        print()

        return input("Pilih menu: ")
