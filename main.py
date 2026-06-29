"""
====================================================
Library Management System

Main Program
====================================================
"""

from core.app_context import AppContext
from menus.main_menu import MainMenu


def main():
    # Inisialisasi seluruh service
    context = AppContext()

    # Load data dari JSON
    context.load()

    try:
        # Jalankan menu utama
        MainMenu(context).run()

    finally:
        # Simpan data saat aplikasi ditutup
        context.save()
        print("\nTerima kasih telah menggunakan Sistem Manajemen Perpustakaan.")


if __name__ == "__main__":
    main()
