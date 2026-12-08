from dataclasses import dataclass

from internal.domain.models.address import Address

"""
Эти классы называются value objects
entity - данные, которые описываются в программе,
                                        но имеют уникальный Id

"""

@dataclass
class User:
    id: str
    tg_id: str
    name: str
    balance: float
    address: Address