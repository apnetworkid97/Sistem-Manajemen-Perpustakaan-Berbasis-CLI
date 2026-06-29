"""
==============================================
App Context

Menghubungkan seluruh service.

==============================================
"""

from core.storage_service import StorageService

from services.inventory_service import InventoryService
from services.loan_service import LoanService
from services.favorite_service import FavoriteService
from services.recommendation_service import RecommendationService
from services.search_service import SearchService
from services.sorting_service import SortingService
from services.report_service import ReportService


class AppContext:

    def __init__(self):

        # Storage
        self.storage = StorageService()

        # Service utama
        self.inventory = InventoryService()

        self.loan = LoanService(self.inventory)

        self.favorite = FavoriteService(self.inventory)

        self.recommendation = RecommendationService(self.inventory)

        self.search = SearchService(self.inventory)

        self.sorting = SortingService(self.inventory)

        self.report = ReportService(
            self.inventory, self.loan, self.favorite, self.recommendation
        )

    # ======================================

    def load(self):

        self.storage.load_all(
            self.inventory, self.loan, self.favorite, self.recommendation
        )

    # ======================================

    def save(self):

        self.storage.save_all(
            self.inventory, self.loan, self.favorite, self.recommendation
        )
