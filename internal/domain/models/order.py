from dataclasses import dataclass

from datetime import datetime

from internal.domain.models.user import User
from internal.domain.models.pizza import Pizza

"""
Эти классы называются value objects
entity - данные, которые описываются в программе,
                                        но имеют уникальный Id

"""

@dataclass
class Order:
    id: str
    user: User
    order: list[Pizza]
    created_at: datetime
    cost: float
