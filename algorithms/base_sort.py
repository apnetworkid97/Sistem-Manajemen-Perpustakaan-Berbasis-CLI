"""
==========================================
Base Class untuk seluruh algoritma sorting
==========================================
"""

from abc import ABC, abstractmethod


class BaseSort(ABC):

    @staticmethod
    @abstractmethod
    def sort(data, key=lambda x: x):
        pass