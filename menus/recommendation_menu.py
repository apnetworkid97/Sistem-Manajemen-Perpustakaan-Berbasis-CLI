"""
==============================================
Recommendation Menu
==============================================
"""

from menus.base_menu import BaseMenu


class RecommendationMenu(BaseMenu):

    @staticmethod
    def show():

        BaseMenu.title("MENU REKOMENDASI")

        print("1. Tambah Rekomendasi")
        print("2. Hapus Rekomendasi")
        print("3. Rekomendasi Berikutnya")
        print("4. Rekomendasi Sebelumnya")
        print("5. Tampilkan Rekomendasi")
        print("6. Atur Ulang Rekomendasi")
        print("0. Kembali")
        print()

        return input("Pilih menu: ")
