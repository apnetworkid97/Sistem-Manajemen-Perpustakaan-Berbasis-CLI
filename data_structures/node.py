"""
==============================================
File : node.py
Project : Library Management System

Generic Node
Digunakan oleh:

- Single Linked List
- Queue
- Circular Single Linked List

==============================================
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Generic, Optional, TypeVar

T = TypeVar("T")


@dataclass
class Node(Generic[T]):
    """
    Generic Node.
    """

    data: T
    next: Optional["Node[T]"] = None
