"""
==============================================
Favorite Menu
==============================================
"""

from menus.base_menu import BaseMenu


class FavoriteMenu(BaseMenu):

    @staticmethod
    def show():

        BaseMenu.title("MENU FAVORIT")

        print("1. Tambah Favorit")
        print("2. Hapus Favorit")
        print("3. Favorit Berikutnya")
        print("4. Tampilkan Favorit")
        print("5. Atur Ulang Favorit")
        print("0. Kembali")
        print()

        return input("Pilih menu: ")
