from dataclasses import dataclass

from datetime import datetime


@dataclass
class Address:
    country: str
    city: str
    street: str
    house: str