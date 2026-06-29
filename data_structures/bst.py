from data_structures.tree_node import TreeNode


class BinarySearchTree:

    def __init__(self):

        self.root = None

    # ====================================
    # INSERT
    # ====================================

    def insert(self, book):

        self.root = self._insert(self.root, book)

    def _insert(self, node, book):

        if node is None:

            return TreeNode(book)

        if book.book_id < node.book.book_id:

            node.left = self._insert(node.left, book)

        elif book.book_id > node.book.book_id:

            node.right = self._insert(node.right, book)

        return node

    # ====================================
    # SEARCH
    # ====================================

    def search(self, book_id):

        return self._search(self.root, book_id)

    def _search(self, node, book_id):

        if node is None:

            return None

        if node.book.book_id == book_id:

            return node.book

        if book_id < node.book.book_id:

            return self._search(node.left, book_id)

        return self._search(node.right, book_id)

    # ====================================
    # MINIMUM NODE
    # ====================================

    def minimum(self, node):

        current = node

        while current.left:

            current = current.left

        return current

    # ====================================
    # DELETE
    # ====================================

    def delete(self, book_id):

        self.root = self._delete(self.root, book_id)

    def _delete(self, node, book_id):

        if node is None:

            return None

        if book_id < node.book.book_id:

            node.left = self._delete(node.left, book_id)

        elif book_id > node.book.book_id:

            node.right = self._delete(node.right, book_id)

        else:

            if node.left is None:

                return node.right

            elif node.right is None:

                return node.left

            successor = self.minimum(node.right)

            node.book = successor.book

            node.right = self._delete(node.right, successor.book.book_id)

        return node

    # ====================================
    # INORDER
    # ====================================

    def inorder(self):

        self._inorder(self.root)

    def _inorder(self, node):

        if node:

            self._inorder(node.left)

            print(node.book)

            self._inorder(node.right)

    # ====================================
    # PREORDER
    # ====================================

    def preorder(self):

        self._preorder(self.root)

    def _preorder(self, node):

        if node:

            print(node.book)

            self._preorder(node.left)

            self._preorder(node.right)

    # ====================================
    # POSTORDER
    # ====================================

    def postorder(self):

        self._postorder(self.root)

    def _postorder(self, node):

        if node:

            self._postorder(node.left)

            self._postorder(node.right)

            print(node.book)
