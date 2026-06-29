"""
=========================================
File : activity.py
=========================================
"""

from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class Activity:

    action: str

    description: str

    created_at: str = field(
        default_factory=lambda: datetime.now().strftime("%d-%m-%Y %H:%M:%S")
    )

    def to_dict(self):

        return {
            "action": self.action,
            "description": self.description,
            "created_at": self.created_at,
        }

    @classmethod
    def from_dict(cls, data):

        return cls(
            action=data["action"],
            description=data["description"],
            created_at=data.get("created_at", datetime.now().strftime("%d-%m-%Y %H:%M:%S")),
        )

    def __str__(self):

        return f"[{self.created_at}] " f"{self.action} -> {self.description}"
