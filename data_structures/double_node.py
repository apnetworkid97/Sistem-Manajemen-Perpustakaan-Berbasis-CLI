"""
==============================================
File : double_node.py

Generic Double Node

Digunakan oleh:

- Double Linked List
- Circular Double Linked List

==============================================
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Generic, Optional, TypeVar

T = TypeVar("T")


@dataclass
class DoubleNode(Generic[T]):
    """
    Generic Double Node.
    """

    data: T

    next: Optional["DoubleNode[T]"] = None

    prev: Optional["DoubleNode[T]"] = None
