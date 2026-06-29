"""
====================================================
File : base_menu.py
Project : Library Management System

Base Menu

Digunakan oleh seluruh menu.

====================================================
"""

import os


class BaseMenu:

    WIDTH = 60

    # ==============================================
    # CLEAR SCREEN
    # ==============================================

    @staticmethod
    def clear():

        os.system("cls" if os.name == "nt" else "clear")

    # ==============================================
    # TITLE
    # ==============================================

    @staticmethod
    def title(text):

        BaseMenu.clear()

        print("=" * BaseMenu.WIDTH)
        print(text.center(BaseMenu.WIDTH))
        print("=" * BaseMenu.WIDTH)

    # ==============================================
    # PAUSE
    # ==============================================

    @staticmethod
    def pause():

        input("\nTekan ENTER untuk melanjutkan...")

    # ==============================================
    # INPUT STRING
    # ==============================================

    @staticmethod
    def input_string(prompt):

        while True:

            value = input(prompt).strip()

            if value:

                return value

            print("Input tidak boleh kosong.")

    # ==============================================
    # INPUT INTEGER
    # ==============================================

    @staticmethod
    def input_int(prompt):

        while True:

            try:

                return int(input(prompt))

            except ValueError:

                print("Masukkan angka yang benar.")

    # ==============================================
    # INPUT POSITIVE INTEGER
    # ==============================================

    @staticmethod
    def input_positive_int(prompt):

        while True:

            value = BaseMenu.input_int(prompt)

            if value >= 0:

                return value

            print("Nilai harus >= 0")

    # ==============================================
    # KONFIRMASI
    # ==============================================

    @staticmethod
    def confirm(prompt="Yakin? (Y/N): "):

        while True:

            answer = input(prompt).strip().lower()

            if answer in ("y", "yes"):

                return True

            if answer in ("n", "no"):

                return False

            print("Masukkan Y atau N.")

    # ==============================================
    # SUCCESS
    # ==============================================

    @staticmethod
    def success(message):

        print(f"\n[BERHASIL] {message}")

    # ==============================================
    # ERROR
    # ==============================================

    @staticmethod
    def error(message):

        print(f"\n[GAGAL] {message}")

    # ==============================================
    # INFO
    # ==============================================

    @staticmethod
    def info(message):

        print(f"\n[INFORMASI] {message}")

    # ==============================================
    # PRINT BOOK TABLE
    # ==============================================

    @staticmethod
    def print_books(books):

        if not books:

            print("\nTidak ada data.")

            return

        print("-" * 110)

        print(
            f"{'ID':<6}"
            f"{'Judul':<30}"
            f"{'Penulis':<20}"
            f"{'Kategori':<18}"
            f"{'Tahun':<8}"
            f"{'Stok':<8}"
        )

        print("-" * 110)

        for book in books:

            print(
                f"{book.book_id:<6}"
                f"{book.title:<30}"
                f"{book.author:<20}"
                f"{book.category:<18}"
                f"{book.year:<8}"
                f"{book.stock:<8}"
            )

        print("-" * 110)

    # ==============================================
    # PRINT HISTORY
    # ==============================================

    @staticmethod
    def print_history(history):

        if not history:

            print("Riwayat kosong.")

            return

        print("-" * 80)

        for item in history:

            print(item)

        print("-" * 80)
