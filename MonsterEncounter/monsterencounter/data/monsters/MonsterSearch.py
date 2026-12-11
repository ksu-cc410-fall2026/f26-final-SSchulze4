"""MonsterSearch.

Inherits from MonsterList and allows for the
search of specific named monsters.

Author: Sean Schule
Version: 0.1
"""
from typing import List
from MonsterEncounter.monsterencounter.data.monsters.Monster import Monster
from MonsterEncounter.monsterencounter.data.monsters.MonsterList import MonsterList


class MonsterSearch(MonsterList):
    """Allows someone to search for a named monster."""

    def find_monster_name(self, name: str) -> List[Monster]:
        """Find monster by name."""
        listing: List[Monster] = []
        for monster in self:
            if name.lower() in monster.name.lower():
                listing.append(monster)
        return listing

    def find_monster_cr(self, cr: str) -> List[Monster]:
        """Find monster by cr."""
        listing: List[Monster] = []
        for monster in self:
            if cr in monster.challenge:
                listing.append(monster)
        return listing
