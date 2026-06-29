from dataclasses import dataclass


@dataclass
class Member:

    member_id: int

    name: str

    major: str

    phone: str

    def __str__(self):

        return f"{self.member_id} - {self.name}"
