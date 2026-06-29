import tempfile
import unittest
import json
import subprocess
import sys
from pathlib import Path

from core.app_context import AppContext
from storage.json_storage import JsonStorage


class LibraryManagementTestCase(unittest.TestCase):

    def setUp(self):

        self.temp_dir = tempfile.TemporaryDirectory()
        self.original_data_folder = JsonStorage.DATA_FOLDER
        JsonStorage.DATA_FOLDER = self.temp_dir.name
        self.context = AppContext()

    def tearDown(self):

        JsonStorage.DATA_FOLDER = self.original_data_folder
        self.temp_dir.cleanup()

    def seed_books(self):

        self.context.inventory.add_book(
            1, "Python Dasar", "Andi Pratama", "Pemrograman", 2024, 5
        )
        self.context.inventory.add_book(
            2, "Struktur Data", "Budi Santoso", "Informatika", 2023, 3
        )
        self.context.inventory.add_book(
            3, "Basis Data", "Dewi Anggraini", "Database", 2021, 2
        )

    def test_inventory_search_and_sorting_flow(self):

        self.seed_books()

        self.assertEqual(self.context.inventory.total_books(), 3)
        self.assertEqual(self.context.search.search_by_id(1).title, "Python Dasar")
        self.assertEqual(
            self.context.search.search_by_title("Struktur Data").author,
            "Budi Santoso",
        )
        self.assertEqual(len(self.context.search.search_by_category("Informatika")), 1)
        self.assertEqual(
            self.context.sorting.sort_by_title("merge")[0].title,
            "Basis Data",
        )

    def test_loan_favorite_recommendation_and_report_flow(self):

        self.seed_books()

        transaction = self.context.loan.borrow_book(1, "Alya")
        self.assertEqual(transaction.status, "BORROWED")
        self.assertEqual(self.context.inventory.get_book_by_id(1).stock, 4)
        self.assertEqual(self.context.report.borrowed_books(), 1)
        self.assertEqual(self.context.report.total_queue(), 1)

        processed = self.context.loan.process_queue()
        self.assertEqual(processed.transaction_id, transaction.transaction_id)
        self.assertEqual(self.context.report.total_queue(), 0)

        returned = self.context.loan.return_book(transaction.transaction_id)
        self.assertEqual(returned.status, "RETURNED")
        self.assertEqual(self.context.inventory.get_book_by_id(1).stock, 5)

        favorite = self.context.favorite.add_favorite(2)
        recommendation = self.context.recommendation.add_recommendation(3)

        self.assertEqual(favorite.book.book_id, 2)
        self.assertEqual(recommendation.book.book_id, 3)
        self.assertEqual(self.context.report.total_favorites(), 1)
        self.assertEqual(self.context.report.total_recommendations(), 1)

    def test_persistence_save_and_load_flow(self):

        self.seed_books()
        self.context.loan.borrow_book(1, "Alya")
        self.context.favorite.add_favorite(2)
        self.context.recommendation.add_recommendation(3)

        self.context.save()

        reloaded_context = AppContext()
        reloaded_context.load()

        self.assertEqual(reloaded_context.inventory.total_books(), 3)
        self.assertEqual(len(reloaded_context.loan.transactions), 1)
        self.assertEqual(reloaded_context.favorite.total(), 1)
        self.assertEqual(reloaded_context.recommendation.total(), 1)

        books_file = Path(self.temp_dir.name) / "books.json"
        self.assertTrue(books_file.exists())

    def test_duplicate_book_id_raises_error(self):

        self.seed_books()

        with self.assertRaises(ValueError):
            self.context.inventory.add_book(
                1, "Python Lanjut", "Fajar", "Pemrograman", 2025, 2
            )

    def test_borrow_out_of_stock_book_raises_error(self):

        self.context.inventory.add_book(
            10, "Matematika Diskrit", "Gina Putri", "Matematika", 2022, 0
        )

        with self.assertRaises(ValueError):
            self.context.loan.borrow_book(10, "Alya")

    def test_return_missing_transaction_raises_error(self):

        self.seed_books()

        with self.assertRaises(ValueError):
            self.context.loan.return_book(999)

    def test_duplicate_favorite_and_recommendation_raise_error(self):

        self.seed_books()
        self.context.favorite.add_favorite(2)
        self.context.recommendation.add_recommendation(3)

        with self.assertRaises(ValueError):
            self.context.favorite.add_favorite(2)

        with self.assertRaises(ValueError):
            self.context.recommendation.add_recommendation(3)

    def test_seed_cli_generates_json_files(self):

        project_root = Path(__file__).resolve().parents[1]

        with tempfile.TemporaryDirectory() as temp_dir:
            result = subprocess.run(
                [
                    sys.executable,
                    "seed.py",
                    "--books",
                    "7",
                    "--transactions",
                    "3",
                    "--favorites",
                    "2",
                    "--recommendations",
                    "2",
                    "--data-dir",
                    temp_dir,
                ],
                cwd=project_root,
                capture_output=True,
                text=True,
                check=False,
            )

            self.assertEqual(result.returncode, 0, result.stderr)

            books = self.load_json(temp_dir, "books.json")
            transactions = self.load_json(temp_dir, "transactions.json")
            favorites = self.load_json(temp_dir, "favorites.json")
            recommendations = self.load_json(temp_dir, "recommendations.json")

            self.assertEqual(len(books), 7)
            self.assertEqual(len(transactions), 3)
            self.assertEqual(len(favorites), 2)
            self.assertEqual(len(recommendations), 2)

    def load_json(self, folder, filename):

        with open(Path(folder) / filename, "r", encoding="utf-8") as file:
            return json.load(file)


if __name__ == "__main__":
    unittest.main()
