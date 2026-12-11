"""Method for the various monster types.

Usage: Contains the method for creating the menu.
Types: aberration, beast, celestial, construct,
dragon, elemental, fey, fiend, giant, humanoid, monstrosity,
ooze, plant, and undead.

Author: Sean Schulze
Version: 0.1
"""
from typing import List, Iterator, Iterable
from MonsterEncounter.monsterencounter.data.monsters.Monster import Monster
from MonsterEncounter.monsterencounter.data.monsters.MonsterList import MonsterList


class Menu:
    """Menu for finding types of monsters.

    Types: aberration, beast, celestial,
    construct, dragon, elemental, fey, fiend,
    giant, humanoid, monstrosity, ooze, plant,
    and undead.
    """

    _monster_list: MonsterList = MonsterList()

    @classmethod
    def monsters(cls, name: str) -> List[Monster]:
        """Creates a list of based on given type."""
        if name == "full":
            return list(cls._monster_list)
        monsters: List[Monster] = []
        for monster in cls._monster_list:
            if monster.name is not None and monster.types is not None:
                if monster.types.lower() == name.lower():
                    monsters.append(monster)
        return monsters

    # Monster types:
    @classmethod
    def aberration(cls) -> List[Monster]:
        """Returns aberrations."""
        return cls.monsters("aberration")

    @classmethod
    def beast(cls) -> List[Monster]:
        """Returns beasts."""
        return cls.monsters("beast")

    @classmethod
    def celestial(cls) -> List[Monster]:
        """Returns celestials."""
        return cls.monsters("celestial")

    @classmethod
    def construct(cls) -> List[Monster]:
        """Returns constructs."""
        return cls.monsters("construct")

    @classmethod
    def dragon(cls) -> List[Monster]:
        """Returns dragons."""
        return cls.monsters("dragon")

    @classmethod
    def elemental(cls) -> List[Monster]:
        """Returns elementals."""
        return cls.monsters("elemental")

    @classmethod
    def fey(cls) -> List[Monster]:
        """Returns fey."""
        return cls.monsters("fey")

    @classmethod
    def fiend(cls) -> List[Monster]:
        """Returns fiends."""
        return cls.monsters("fiend")

    @classmethod
    def giant(cls) -> List[Monster]:
        """Returns giants."""
        return cls.monsters("giant")

    @classmethod
    def humanoid(cls) -> List[Monster]:
        """Returns humanoids."""
        return cls.monsters("humanoid")

    @classmethod
    def monstrosity(cls) -> List[Monster]:
        """Returns monstrosities."""
        return cls.monsters("monstrosity")

    @classmethod
    def ooze(cls) -> List[Monster]:
        """Returns oozes."""
        return cls.monsters("ooze")

    @classmethod
    def plant(cls) -> List[Monster]:
        """Returns plants."""
        return cls.monsters("plant")

    @classmethod
    def undead(cls) -> List[Monster]:
        """Returns undead."""
        return cls.monsters("undead")

    @classmethod
    def full(cls) -> List[Monster]:
        """Returns full list."""
        return cls.monsters("full")

    def __iter__(self) -> Iterator[Monster]:
        """Iterates."""
        return iter(self.full())

    @staticmethod
    def filter_cr(menu: Iterable[Monster], crmin: int, crmax: int) -> List[Monster]:
        """Iterates over menu for given cr range."""
        output: List[Monster] = []

        if crmin < 0 and crmax < 0:
            return list(menu)

        if crmax < 0:
            crmax = 10000

        for monster in menu:
            if monster.cr is not None:
                try:
                    cr = float(monster.cr)
                    if crmin <= cr <= crmax:
                        output.append(monster)
                except (TypeError, ValueError):
                    continue

        return output

    @staticmethod
    def filter_health(menu: Iterable[Monster], hpmin: int, hpmax: int) -> List[Monster]:
        """Iterates over menu for given health range."""
        output: List[Monster] = []

        if hpmin < 0 and hpmax < 0:
            return list(menu)

        if hpmax < 0:
            hpmax = 10000

        for monster in menu:
            if monster.total_hit_points is not None:
                try:
                    hp = int(monster.total_hit_points)
                    if hpmin <= hp <= hpmax:
                        output.append(monster)
                except (TypeError, ValueError):
                    continue

        return output

    @staticmethod
    def filter_legendary(menu: Iterable[Monster]) -> List[Monster]:
        """Iterates over menu for legendary monsters."""
        output: List[Monster] = []
        for monster in menu:
            try:
                if monster.legendary_actions is not None:
                    output.append(monster)
            except Exception:
                continue
        return output
