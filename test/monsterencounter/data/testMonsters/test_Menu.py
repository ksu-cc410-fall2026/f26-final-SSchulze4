"""Method for testing Menu.

Usage: Contains the method detailing tests for
Menu.py.
Types: aberration, beast, celestial, construct,
dragon, elemental, fey, fiend, giant, humanoid, monstrosity,
ooze, plant, and undead.

Author: Sean Schulze
Version: 0.1
"""
from typing import List
import pytest
from unittest.mock import MagicMock
from MonsterEncounter.monsterencounter.data.monsters.Monster import Monster
from MonsterEncounter.monsterencounter.data.monsters.Menu import Menu


class TestMenu:
    """Testing Menu.py."""

    def fake(self) -> List[Monster]:
        """Fake list of monsters."""
        data = [
            {"name": "Aboleth", "types": "aberration"},
            {"name": "Ape", "types": "beast"},
            {"name": "Angel", "types": "celestial"},
            {"name": "Animated Armor", "types": "construct"},
            {"name": "Adult Copper Dragon", "types": "dragon"},
            {"name": "Air Elemental", "types": "elemental"},
            {"name": "Dryad", "types": "fey"},
            {"name": "Balor", "types": "fiend"},
            {"name": "Fire Giant", "types": "giant"},
            {"name": "Acolyte", "types": "humanoid"},
            {"name": "Basilisk", "types": "monstrosity"},
            {"name": "Black Pudding", "types": "ooze"},
            {"name": "Awakened Shrub", "types": "plant"},
            {"name": "Banshee", "types": "undead"}
        ]
        monsters: List[Monster] = []
        for item in data:
            monster: Monster = MagicMock(spec=Monster)
            monster.name = item["name"]
            monster.types = item["types"]
            monster.cr = 0.0
            monster.total_hit_points = 0
            monster.legendary_actions = None
            monsters.append(monster)

        return monsters

    @pytest.mark.parametrize("name, count", [("aberration", 1), ("beast", 1), ("celestial", 1), ("construct", 1),
                             ("dragon", 1), ("elemental", 1), ("fey", 1), ("fiend", 1), ("giant", 1), ("humanoid", 1),
                             ("monstrosity", 1), ("ooze", 1), ("plant", 1), ("undead", 1), ("Jimmy", 0)])
    def test_each_function_returns_only_its_type(self, name: str, count: int) -> None:
        """Testing each function returns only itself."""
        menu: Menu = Menu()
        Menu._monster_list = self.fake()
        result: List[Monster] = menu.monsters(name)
        assert len(result) == count
        for x in result:
            assert x.types == name

    def test_init_list_populated(self) -> None:
        """Monster list is populated."""
        menu: Menu = Menu()
        Menu._monster_list = self.fake()
        assert len(menu._monster_list) > 0

    def test_aberration_gives_aberation(self) -> None:
        """Aberration will only return aberration."""
        menu: Menu = Menu()
        Menu._monster_list = self.fake()
        x: List[Monster] = menu.aberration()
        for y in x:
            assert y.types == "aberration"

    def test_beast_gives_beast(self) -> None:
        """Beast will only return beasts."""
        menu: Menu = Menu()
        Menu._monster_list = self.fake()
        x: List[Monster] = menu.beast()
        for y in x:
            assert y.types == "beast"

    def test_celestial_gives_celestial(self) -> None:
        """Celestial will only return celestials."""
        menu: Menu = Menu()
        Menu._monster_list = self.fake()
        x: List[Monster] = menu.celestial()
        for y in x:
            assert y.types == "celestial"

    def test_construct_gives_construct(self) -> None:
        """Construct will only return constructs."""
        menu: Menu = Menu()
        Menu._monster_list = self.fake()
        x: List[Monster] = menu.construct()
        for y in x:
            assert y.types == "construct"

    def test_dragon_gives_dragon(self) -> None:
        """Dragon will only return dragons."""
        menu: Menu = Menu()
        Menu._monster_list = self.fake()
        x: List[Monster] = menu.dragon()
        for y in x:
            assert y.types == "dragon"

    def test_elemental_gives_elemental(self) -> None:
        """Elemental will only return elementals."""
        menu: Menu = Menu()
        Menu._monster_list = self.fake()
        x: List[Monster] = menu.elemental()
        for y in x:
            assert y.types == "elemental"

    def test_fey_gives_fey(self) -> None:
        """Fey will only return fey."""
        menu: Menu = Menu()
        Menu._monster_list = self.fake()
        x: List[Monster] = menu.fey()
        for y in x:
            assert y.types == "fey"

    def test_fiend_gives_fiend(self) -> None:
        """Fiend will only return fiends."""
        menu: Menu = Menu()
        Menu._monster_list = self.fake()
        x: List[Monster] = menu.fiend()
        for y in x:
            assert y.types == "fiend"

    def test_giant_gives_giant(self) -> None:
        """Giant will only return giants."""
        menu: Menu = Menu()
        Menu._monster_list = self.fake()
        x: List[Monster] = menu.giant()
        for y in x:
            assert y.types == "giant"

    def test_humanoid_gives_humanoid(self) -> None:
        """Humanoid will only return humanoids."""
        menu: Menu = Menu()
        Menu._monster_list = self.fake()
        x: List[Monster] = menu.humanoid()
        for y in x:
            assert y.types == "humanoid"

    def test_monstrosity_gives_monstrosity(self) -> None:
        """Monstrosity will only return monstrosities."""
        menu: Menu = Menu()
        Menu._monster_list = self.fake()
        x: List[Monster] = menu.monstrosity()
        for y in x:
            assert y.types == "monstrosity"

    def test_ooze_gives_ooze(self) -> None:
        """Ooze will only return oozes."""
        menu: Menu = Menu()
        Menu._monster_list = self.fake()
        x: List[Monster] = menu.ooze()
        for y in x:
            assert y.types == "ooze"

    def test_plant_gives_plant(self) -> None:
        """Plant will only return plants."""
        menu: Menu = Menu()
        Menu._monster_list = self.fake()
        x: List[Monster] = menu.plant()
        for y in x:
            assert y.types == "plant"

    def test_undead_gives_undead(self) -> None:
        """Undead will only return undead."""
        menu: Menu = Menu()
        Menu._monster_list = self.fake()
        x: List[Monster] = menu.undead()
        for y in x:
            assert y.types == "undead"

    def test_full_returns_all_monsters(self) -> None:
        """Full returns all monsters."""
        Menu._monster_list = self.fake()
        result: List[Monster] = Menu.full()
        assert len(result) == 14

    def test_monsters_case_insensitive(self) -> None:
        """Monster type search is case-insensitive."""
        Menu._monster_list = self.fake()
        result: List[Monster] = Menu.monsters("ABERRATION")
        assert len(result) == 1
        assert result[0].name == "Aboleth"

    @pytest.mark.parametrize("crmin, crmax, expected", [
                            (0, 1, ["Aboleth", "Ape"]),
                            (2, 5, ["Angel"]),
                            (0, 0, ["Aboleth"]),
                            (-1, -1, ["Aboleth", "Ape", "Angel"]),
                        ])
    def test_filter_cr(self, crmin: int, crmax: int, expected: List[str]) -> None:
        """Testing CR filtering."""
        monsters = self.fake()
        monsters[0].cr = 0.0
        monsters[1].cr = 1.0
        monsters[2].cr = 3.0
        result = Menu.filter_cr(monsters[:3], crmin, crmax)
        assert [monster.name for monster in result] == expected

    @pytest.mark.parametrize("hpmin, hpmax, expected", [
                            (10, 30, ["Aboleth", "Ape"]),
                            (40, 60, ["Angel"]),
                            (20, 20, ["Ape"]),
                            (-1, -1, ["Aboleth", "Ape", "Angel"]),
                        ])
    def test_filter_health(self, hpmin: int, hpmax: int, expected: List[str]) -> None:
        """Testing health filtering."""
        monsters = self.fake()
        monsters[0].total_hit_points = 10
        monsters[1].total_hit_points = 20
        monsters[2].total_hit_points = 50
        result = Menu.filter_health(monsters[:3], hpmin, hpmax)
        assert [monster.name for monster in result] == expected

    def test_filter_legendary(self) -> None:
        """Only monsters with legendary actions are returned."""
        monsters = self.fake()
        monsters[0].legendary_actions = "Tentacle"
        monsters[1].legendary_actions = None
        monsters[2].legendary_actions = "Tail Attack"
        result = Menu.filter_legendary(monsters[:3])
        assert len(result) == 2
        assert result[0].name == "Aboleth"
        assert result[1].name == "Angel"

    def test_full_returns_copy(self) -> None:
        """Full returns a copy of the monster list."""
        Menu._monster_list = self.fake()
        result = Menu.full()
        assert result is not Menu._monster_list
        result.pop()
        assert len(Menu._monster_list) == 14
