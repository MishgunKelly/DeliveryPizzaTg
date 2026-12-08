from dataclasses import dataclass

"""
Эти классы называются value objects
value objects (VO) - данные, которые описываются в программе,
                                        но не имеют уникального Id
"""


@dataclass
class Ingredient:
    name: str
    cost_per_100gr: float


@dataclass
class Pizza:
    name: str
    diameter: int
    receipt: list[tuple[Ingredient,float|int]]