"""
====================================================
File : binary_search_tree.py

Generic Binary Search Tree

Digunakan untuk:
- Index Buku
- Data Generic lainnya

====================================================
"""

from __future__ import annotations

from typing import Callable, Generic, Optional, TypeVar

from data_structures.tree_node import TreeNode

T = TypeVar("T")


class BinarySearchTree(Generic[T]):

    def __init__(self, key: Callable[[T], int]):

        self.root: Optional[TreeNode[T]] = None

        self.key = key

        self.size = 0

    # ===================================
    # BASIC
    # ===================================

    def is_empty(self):

        return self.root is None

    def count(self):

        return self.size

    # ===================================
    # INSERT
    # ===================================

    def insert(self, data: T):

        self.root = self._insert(self.root, data)

    def _insert(self, node, data):

        if node is None:

            self.size += 1

            return TreeNode(data)

        if self.key(data) < self.key(node.data):

            node.left = self._insert(node.left, data)

        elif self.key(data) > self.key(node.data):

            node.right = self._insert(node.right, data)

        return node

    # ===================================
    # SEARCH
    # ===================================

    def search(self, value):

        return self._search(self.root, value)

    def _search(self, node, value):

        if node is None:

            return None

        if value == self.key(node.data):

            return node.data

        if value < self.key(node.data):

            return self._search(node.left, value)

        return self._search(node.right, value)

    # ===================================
    # MINIMUM
    # ===================================

    def minimum(self):

        if self.root is None:

            return None

        node = self.root

        while node.left:

            node = node.left

        return node.data

    # ===================================
    # MAXIMUM
    # ===================================

    def maximum(self):

        if self.root is None:

            return None

        node = self.root

        while node.right:

            node = node.right

        return node.data

    # ===================================
    # HEIGHT
    # ===================================

    def height(self):

        return self._height(self.root)

    def _height(self, node):

        if node is None:

            return 0

        return 1 + max(self._height(node.left), self._height(node.right))

    # ===================================
    # INORDER
    # ===================================

    def inorder(self):

        result = []

        self._inorder(self.root, result)

        return result

    def _inorder(self, node, result):

        if node:

            self._inorder(node.left, result)

            result.append(node.data)

            self._inorder(node.right, result)

    # ===================================
    # PREORDER
    # ===================================

    def preorder(self):

        result = []

        self._preorder(self.root, result)

        return result

    def _preorder(self, node, result):

        if node:

            result.append(node.data)

            self._preorder(node.left, result)

            self._preorder(node.right, result)

    # ===================================
    # POSTORDER
    # ===================================

    def postorder(self):

        result = []

        self._postorder(self.root, result)

        return result

    def _postorder(self, node, result):

        if node:

            self._postorder(node.left, result)

            self._postorder(node.right, result)

            result.append(node.data)

    # ===================================
    # TO LIST
    # ===================================

    def to_list(self):

        return self.inorder()

    # ===================================
    # CLEAR
    # ===================================

    def clear(self):

        self.root = None

        self.size = 0
