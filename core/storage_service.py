"""
==============================================
Storage Service

Mengatur proses save/load seluruh data.

==============================================
"""

from storage.json_storage import JsonStorage


class StorageService:

    def __init__(self):

        self.storage = JsonStorage()

    # ======================================

    def save_all(self, inventory, loan, favorite, recommendation):

        inventory.save(self.storage)

        loan.save(self.storage)

        favorite.save(self.storage)

        recommendation.save(self.storage)

    # ======================================

    def load_all(self, inventory, loan, favorite, recommendation):

        inventory.load(self.storage)

        loan.load(self.storage)

        favorite.load(self.storage)

        recommendation.load(self.storage)
