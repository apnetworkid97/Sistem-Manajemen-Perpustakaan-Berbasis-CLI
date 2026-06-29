"""
==============================================
File : tree_node.py

Tree Node

Digunakan oleh:

Binary Search Tree

==============================================
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Generic, Optional, TypeVar

T = TypeVar("T")


@dataclass
class TreeNode(Generic[T]):
    """
    Generic Tree Node.
    """

    data: T

    left: Optional["TreeNode[T]"] = None

    right: Optional["TreeNode[T]"] = None
