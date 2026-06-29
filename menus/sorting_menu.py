"""
==============================================
Sorting Menu
==============================================
"""

from menus.base_menu import BaseMenu


class SortingMenu(BaseMenu):

    @staticmethod
    def show():

        BaseMenu.title("MENU PENGURUTAN")

        print("1. Urut Gelembung")
        print("2. Urut Seleksi")
        print("3. Urut Sisip")
        print("4. Urut Gabung")
        print("5. Urut Shell")
        print("0. Kembali")
        print()

        return input("Pilih menu: ")
