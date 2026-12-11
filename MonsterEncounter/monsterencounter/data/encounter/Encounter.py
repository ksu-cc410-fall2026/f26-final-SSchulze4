"""Method for D&D Encounter.

Usage: Contains the method for adding monsters to encounter.
Types: aberration, beast, celestial, construct,
dragon, elemental, fey, fiend, giant, humanoid, monstrosity,
ooze, plant, and undead.

Author: Sean Schulze
Version: 0.1
"""
from typing import List, Iterator, Iterable
from MonsterEncounter.monsterencounter.data.monsters.Monster import Monster


class Encounter(Iterable[Monster]):
    """Represents the encounter."""

    def __init__(self) -> None:
        """Constructor."""
        self._monsters: List[Monster] = []
        self._totalcr: float = 0.0

    def __iter__(self) -> Iterator[Monster]:
        """Returns and iterations of the monsters."""
        return iter(self._monsters)

    def __len__(self) -> int:
        """Returns the length of the list."""
        return len(self._monsters)

    def __contains__(self, monster: Monster) -> bool:
        """If monster is in list."""
        for x in self._monsters:
            if x is monster:
                return True
        return False

    def add_monster(self, monster: Monster) -> None:
        """Adds given monster to monster list."""
        self._monsters.append(monster)
        self.totalcr
        self.enemies

    def remove_monster(self, monster: Monster) -> None:
        """Removes given monster from list."""
        index = 0
        for x in self._monsters:
            if x is monster:
                self._monsters.pop(index)
                self.totalcr
                self.enemies
                return
            index += 1

    def __getitem__(self, index: int) -> Monster:
        """Returns monster at given index."""
        return self._monsters[index]

    @property
    def totalcr(self) -> float:
        """Gets total cr from all monsters."""
        self._totalcr = 0
        for monster in self._monsters:
            if monster.cr is not None:
                self._totalcr += monster.cr
        return self._totalcr

    @property
    def enemies(self) -> int:
        """Gets num of enemies for order."""
        return len(self._monsters)

    def clear(self) -> None:
        """Clears away all monsters."""
        self._monsters = []

    def __eq__(self, other: object) -> bool:
        """Compares encounter with another object."""
        if isinstance(other, list):
            return self._monsters == other
        return NotImplemented
