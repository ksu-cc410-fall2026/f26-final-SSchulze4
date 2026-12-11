"""Testing TypePanel.

Various tests for the Type panel.

Author: Sean Schulze
Version: 0.1
"""
from typing import List
from MonsterEncounter.monsterencounter.data.monsters.Monster import Monster
from MonsterEncounter.monsterencounter.gui.TypePanel import TypePanel
from MonsterEncounter.monsterencounter.gui.PrimaryWindow import PrimaryWindow


class TestTypePanel:
    """Test Class for TypePanel."""

    def test_default_constructor(self) -> None:
        """Test the default constructor."""
        panel: TypePanel = TypePanel(PrimaryWindow(), [])
        assert panel._monsters == []

    def test_constructor_with_monsters(self) -> None:
        """Testing with monsters."""
        monsters: List[Monster] = [Monster(), Monster()]
        panel: TypePanel = TypePanel(PrimaryWindow(), monsters)
        assert panel._monsters == monsters
