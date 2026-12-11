"""Method for testing Encounter.

Usage: Contains the method for testing
Encounter.py.

Author: Sean Schulze
Version: 0.1
"""
import pytest
from unittest.mock import MagicMock
from MonsterEncounter.monsterencounter.data.encounter.Encounter import Encounter
from MonsterEncounter.monsterencounter.data.monsters.Monster import Monster


class TestEncounter:
    """Unit tests for encounter."""

    def test_init(self) -> None:
        """Tests init."""
        encounter: Encounter = Encounter()
        assert len(encounter) == 0
        assert encounter.totalcr == 0.0
        assert encounter.enemies == 0

    def test_iter(self) -> None:
        """Tests iteration."""
        encounter: Encounter = Encounter()
        monster1: Monster = MagicMock(spec=Monster)
        monster1.cr = 1.0
        monster2: Monster = MagicMock(spec=Monster)
        monster2.cr = 2.0
        encounter.add_monster(monster1)
        encounter.add_monster(monster2)
        assert encounter == [monster1, monster2]

    def test_len(self) -> None:
        """Tests length of the list."""
        encounter: Encounter = Encounter()
        monster1: Monster = MagicMock(spec=Monster)
        monster1.cr = 1.0
        monster2: Monster = MagicMock(spec=Monster)
        monster2.cr = 2.0
        encounter.add_monster(monster1)
        encounter.add_monster(monster2)
        assert len(encounter) == 2

    def test_contains(self) -> None:
        """Tests whether monster is contained within."""
        encounter: Encounter = Encounter()
        monster1: Monster = MagicMock(spec=Monster)
        monster1.cr = 1.0
        monster2: Monster = MagicMock(spec=Monster)
        monster2.cr = 2.0
        encounter.add_monster(monster1)
        encounter.add_monster(monster2)
        assert monster1 in encounter
        assert monster2 in encounter

    def test_add_monster(self) -> None:
        """Tests adding monster adds to list."""
        encounter: Encounter = Encounter()
        monster1: Monster = MagicMock(spec=Monster)
        monster1.cr = 1.0
        monster2: Monster = MagicMock(spec=Monster)
        monster2.cr = 2.0
        encounter.add_monster(monster1)
        assert len(encounter) == 1
        assert encounter[0] is monster1
        encounter.add_monster(monster2)
        assert len(encounter) == 2
        assert encounter[1] is monster2

    def test_remove_monster(self) -> None:
        """Tests removing monster removes from list."""
        encounter: Encounter = Encounter()
        monster1: Monster = MagicMock(spec=Monster)
        monster1.cr = 1.0
        monster2: Monster = MagicMock(spec=Monster)
        monster2.cr = 2.0
        encounter.add_monster(monster1)
        encounter.add_monster(monster2)
        assert len(encounter) == 2
        assert monster1 in encounter
        assert monster2 in encounter
        encounter.remove_monster(monster2)
        assert len(encounter) == 1
        assert monster2 not in encounter

    def test_getitem(self) -> None:
        """Tests getting specific monster from index."""
        encounter: Encounter = Encounter()
        monster1: Monster = MagicMock(spec=Monster)
        monster1.cr = 1.0
        monster2: Monster = MagicMock(spec=Monster)
        monster2.cr = 2.0
        encounter.add_monster(monster1)
        encounter.add_monster(monster2)
        assert encounter[0] is monster1
        assert encounter[1] is monster2
        assert encounter[0] is not monster2
        assert encounter[1] is not monster1

    def test_bad_index_getitem(self) -> None:
        """Tests bad/no index to monster list raises error."""
        encounter: Encounter = Encounter()
        with pytest.raises(IndexError):
            encounter[0]

    def test_totalcr(self) -> None:
        """Tests total cr increases with each monster."""
        encounter: Encounter = Encounter()
        monster1: Monster = MagicMock(spec=Monster)
        monster1.cr = 1.0
        monster2: Monster = MagicMock(spec=Monster)
        monster2.cr = 2.0
        encounter.add_monster(monster1)
        assert encounter.totalcr == 1.0
        encounter.add_monster(monster2)
        assert encounter.totalcr == 3.0

    def test_enemies_count(self) -> None:
        """Tests enemies count is accurate."""
        encounter: Encounter = Encounter()
        monster1: Monster = MagicMock(spec=Monster)
        monster1.cr = 1.0
        monster2: Monster = MagicMock(spec=Monster)
        monster2.cr = 2.0
        encounter.add_monster(monster1)
        assert encounter.enemies == 1
        encounter.add_monster(monster2)
        assert encounter.enemies == 2

    def test_clear_clears_list(self) -> None:
        """Tests clearing list."""
        encounter: Encounter = Encounter()
        monster1: Monster = MagicMock(spec=Monster)
        monster1.cr = 1.0
        monster2: Monster = MagicMock(spec=Monster)
        monster2.cr = 2.0
        encounter.add_monster(monster1)
        assert encounter.enemies == 1
        encounter.add_monster(monster2)
        assert encounter.enemies == 2
        encounter.clear()
        assert len(encounter) == 0
        assert encounter.totalcr == 0.0
        assert encounter.enemies == 0
