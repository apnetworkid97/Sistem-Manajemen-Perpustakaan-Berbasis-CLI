"""
Seeder CLI untuk membuat data contoh aplikasi perpustakaan.
"""

from __future__ import annotations

import argparse
import random
from datetime import datetime, timedelta
from pathlib import Path

from storage.json_storage import JsonStorage


BOOK_TITLES = [
    "Python Dasar",
    "Struktur Data",
    "Algoritma Pemrograman",
    "Basis Data",
    "Jaringan Komputer",
    "Pemrograman Web",
    "Kecerdasan Buatan",
    "Sistem Operasi",
    "Analisis Sistem",
    "Keamanan Informasi",
    "Matematika Diskrit",
    "Pemrograman Berorientasi Objek",
    "Rekayasa Perangkat Lunak",
    "Data Mining",
    "Cloud Computing",
]

AUTHORS = [
    "Andi Pratama",
    "Budi Santoso",
    "Citra Lestari",
    "Dewi Anggraini",
    "Eko Nugroho",
    "Fajar Hidayat",
    "Gina Putri",
    "Hana Safitri",
]

CATEGORIES = [
    "Pemrograman",
    "Informatika",
    "Database",
    "Jaringan",
    "Keamanan",
    "Matematika",
]

BORROWERS = [
    "Alya",
    "Bagas",
    "Cahya",
    "Dinda",
    "Farhan",
    "Intan",
    "Raka",
    "Salsa",
]


def parse_args():
    parser = argparse.ArgumentParser(
        description="Generate data contoh untuk Sistem Manajemen Perpustakaan."
    )
    parser.add_argument("--books", type=int, default=20, help="Jumlah buku.")
    parser.add_argument(
        "--transactions", type=int, default=8, help="Jumlah transaksi peminjaman."
    )
    parser.add_argument("--favorites", type=int, default=5, help="Jumlah favorit.")
    parser.add_argument(
        "--recommendations", type=int, default=5, help="Jumlah rekomendasi."
    )
    parser.add_argument(
        "--seed", type=int, default=123, help="Seed random agar hasil konsisten."
    )
    parser.add_argument(
        "--data-dir",
        default=None,
        help="Folder tujuan data JSON. Default: folder data di project.",
    )
    return parser.parse_args()


def generate_books(total_books, rng):
    books = []

    for index in range(1, total_books + 1):
        base_title = BOOK_TITLES[(index - 1) % len(BOOK_TITLES)]
        title = base_title if index <= len(BOOK_TITLES) else f"{base_title} Jilid {index}"

        books.append(
            {
                "book_id": index,
                "title": title,
                "author": rng.choice(AUTHORS),
                "category": rng.choice(CATEGORIES),
                "year": rng.randint(2018, 2026),
                "stock": rng.randint(1, 8),
            }
        )

    return books


def generate_transactions(total_transactions, books, rng):
    transactions = []
    available_books = {book["book_id"]: book for book in books}

    for index in range(1, total_transactions + 1):
        borrowable_books = [book for book in available_books.values() if book["stock"] > 0]

        if not borrowable_books:
            break

        book = rng.choice(borrowable_books)
        status = rng.choice(["BORROWED", "RETURNED"])

        if status == "BORROWED":
            book["stock"] -= 1

        borrow_date = datetime.now() - timedelta(days=rng.randint(0, 30))

        transactions.append(
            {
                "transaction_id": index,
                "book_id": book["book_id"],
                "borrower": rng.choice(BORROWERS),
                "borrow_date": borrow_date.strftime("%d-%m-%Y %H:%M:%S"),
                "status": status,
            }
        )

    return transactions


def generate_book_refs(total_items, books, id_key, rng):
    selected_books = rng.sample(books, k=min(total_items, len(books)))
    created_at = datetime.now().strftime("%d-%m-%Y %H:%M:%S")

    return [
        {
            id_key: index,
            "book_id": book["book_id"],
            "created_at": created_at,
        }
        for index, book in enumerate(selected_books, start=1)
    ]


def save_seed_data(args):
    rng = random.Random(args.seed)
    project_root = Path(__file__).resolve().parent
    data_dir = Path(args.data_dir) if args.data_dir else project_root / "data"

    JsonStorage.DATA_FOLDER = str(data_dir)
    storage = JsonStorage()

    books = generate_books(args.books, rng)
    transactions = generate_transactions(args.transactions, books, rng)
    favorites = generate_book_refs(args.favorites, books, "favorite_id", rng)
    recommendations = generate_book_refs(
        args.recommendations, books, "recommendation_id", rng
    )

    storage.save("books.json", books)
    storage.save("transactions.json", transactions)
    storage.save("favorites.json", favorites)
    storage.save("recommendations.json", recommendations)

    return data_dir, books, transactions, favorites, recommendations


def main():
    args = parse_args()

    if args.books < 1:
        raise SystemExit("Jumlah buku harus minimal 1.")

    for name in ("transactions", "favorites", "recommendations"):
        if getattr(args, name) < 0:
            raise SystemExit(f"Jumlah {name} tidak boleh negatif.")

    data_dir, books, transactions, favorites, recommendations = save_seed_data(args)

    print("Seeder selesai.")
    print(f"Folder data      : {data_dir}")
    print(f"Total buku       : {len(books)}")
    print(f"Total transaksi  : {len(transactions)}")
    print(f"Total favorit    : {len(favorites)}")
    print(f"Total rekomendasi: {len(recommendations)}")


if __name__ == "__main__":
    main()
