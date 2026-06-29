from menus.base_menu import BaseMenu


class InventoryMenu(BaseMenu):

    @staticmethod
    def show():

        BaseMenu.title("MENU INVENTARIS BUKU")

        print("1. Tambah Buku")
        print("2. Hapus Buku")
        print("3. Ubah Buku")
        print("4. Tampilkan Buku")
        print("5. Cari Buku")
        print("0. Kembali")
        print()

        return input("Pilih menu: ")
