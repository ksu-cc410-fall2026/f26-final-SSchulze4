"""Testing MonsterPanel.

Various tests for the panel.

Author: Sean Schulze
Version: 0.1
"""
import pytest
from MonsterEncounter.monsterencounter.data.monsters.Monster import Monster
from MonsterEncounter.monsterencounter.data.enum.Difficulty import Difficulty
from MonsterEncounter.monsterencounter.gui.MonsterPanel import MonsterPanel
from MonsterEncounter.monsterencounter.gui.PrimaryWindow import PrimaryWindow


class TestMonsterPanel:
    """Test Class for MonsterPanel."""

    def test_default_constructor(self) -> None:
        """Test the default constructor."""
        panel: MonsterPanel = MonsterPanel(PrimaryWindow())
        assert isinstance(panel._monster, Monster)

    def test_existing_monster(self) -> None:
        """Tests constructor with existing monster."""
        monster: Monster = Monster()
        panel: MonsterPanel = MonsterPanel(PrimaryWindow(), monster)
        assert panel._monster is monster

    def test_bad_action_command(self) -> None:
        """Testing bad actions."""
        panel: MonsterPanel = MonsterPanel(PrimaryWindow())
        try:
            panel.action_performed("bad")
        except Exception:
            pytest.fail("Unexpected Exception")

    @pytest.mark.parametrize("difficulty", [Difficulty.MINION, Difficulty.NORMAL, Difficulty.BOSS])
    def test_difficulty_combo_box(self, difficulty: Difficulty) -> None:
        """Tests Difficulty Combo Box."""
        monster: Monster = Monster()
        monster.save_original_stats()
        panel: MonsterPanel = MonsterPanel(PrimaryWindow(), monster)
        panel._difficulty.set(str(difficulty))
        panel.action_performed("save")
        monster.save_original_stats()
        assert monster.difficulty is difficulty

    @pytest.mark.parametrize("difficulty", [Difficulty.MINION, Difficulty.NORMAL, Difficulty.BOSS])
    def test_difficulty_combo_box_sets_correctly(self, difficulty: Difficulty) -> None:
        """Tests Difficulty Combo Box."""
        monster: Monster = Monster()
        monster.save_original_stats()
        monster.difficulty = difficulty
        panel: MonsterPanel = MonsterPanel(PrimaryWindow(), monster)
        assert panel._difficulty.get() == str(difficulty)

    def test_cancel_button(self) -> None:
        """Tests the cancel button."""
        monster: Monster = Monster()
        monster.difficulty = Difficulty.NORMAL
        panel: MonsterPanel = MonsterPanel(PrimaryWindow(), monster)
        panel._difficulty.set(str(Difficulty.BOSS))
        panel.action_performed("cancel")
        assert monster.difficulty == Difficulty.NORMAL

    def test_save_button(self) -> None:
        """Tests the save button."""
        monster: Monster = Monster()
        monster.save_original_stats()
        panel: MonsterPanel = MonsterPanel(PrimaryWindow(), monster)
        panel._difficulty.set(str(Difficulty.BOSS))
        panel.action_performed("save")
        assert monster.difficulty == Difficulty.BOSS

    def test_current_hp_entry_save(self) -> None:
        """Tests if current hp shows."""
        monster: Monster = Monster()
        monster.total_hit_points = 100
        monster.current_hit_points = 50
        panel: MonsterPanel = MonsterPanel(PrimaryWindow(), monster, buttons=False)
        panel._current_hp.set("25")
        panel.action_performed("save")
        assert monster.current_hit_points == 25

    def test_current_hp_entry_not_save(self) -> None:
        """Tests if current hp shows."""
        monster: Monster = Monster()
        monster.total_hit_points = 100
        monster.current_hit_points = 50
        panel: MonsterPanel = MonsterPanel(PrimaryWindow(), monster, buttons=False)
        panel._current_hp.set("25")
        assert monster.current_hit_points == 50

    # https://www.geeksforgeeks.org/python/how-to-get-the-tkinter-label-text/
    @pytest.mark.parametrize("sides", (20, 12, 10, 8, 6, 4))
    def test_dice_rolling(self, sides: int) -> None:
        """Testing each dice rolls correctly."""
        monster = Monster()
        panel: MonsterPanel = MonsterPanel(PrimaryWindow(), monster)
        panel.rolling_dice(sides)
        result = int(panel._dice_result.cget("text").split(": ")[1])
        assert 1 <= result <= sides

    def test_dice_starting_str(self) -> None:
        """Start of the page, no dice selected."""
        monster = Monster()
        panel: MonsterPanel = MonsterPanel(PrimaryWindow(), monster)
        assert panel._dice_result.cget("text") == "Rolled: "

    def test_strength_and_mod(self) -> None:
        """Tests strength core stat and mod."""
        monster = Monster()
        monster.strength = 15
        panel: MonsterPanel = MonsterPanel(PrimaryWindow(), monster)
        assert panel._monster.strength == 15
        assert panel._monster.strength_mod() == 2

    def test_dexterity_and_mod(self) -> None:
        """Tests dexterity core stat and mod."""
        monster = Monster()
        monster.dexterity = 15
        panel: MonsterPanel = MonsterPanel(PrimaryWindow(), monster)
        assert panel._monster.dexterity == 15
        assert panel._monster.dexterity_mod() == 2

    def test_constitution_and_mod(self) -> None:
        """Tests constitution core stat and mod."""
        monster = Monster()
        monster.constitution = 15
        panel: MonsterPanel = MonsterPanel(PrimaryWindow(), monster)
        assert panel._monster.constitution == 15
        assert panel._monster.constitution_mod() == 2

    def test_intelligence_and_mod(self) -> None:
        """Tests intelligence core stat and mod."""
        monster = Monster()
        monster.intelligence = 15
        panel: MonsterPanel = MonsterPanel(PrimaryWindow(), monster)
        assert panel._monster.intelligence == 15
        assert panel._monster.intelligence_mod() == 2

    def test_wisdom_and_mod(self) -> None:
        """Tests wisdom core stat and mod."""
        monster = Monster()
        monster.wisdom = 15
        panel: MonsterPanel = MonsterPanel(PrimaryWindow(), monster)
        assert panel._monster.wisdom == 15
        assert panel._monster.wisdom_mod() == 2

    def test_charisma_and_mod(self) -> None:
        """Tests charisma core stat and mod."""
        monster = Monster()
        monster.charisma = 15
        panel: MonsterPanel = MonsterPanel(PrimaryWindow(), monster)
        assert panel._monster.charisma == 15
        assert panel._monster.charisma_mod() == 2

    def test_armor_class(self) -> None:
        """Tests armor class."""
        monster = Monster()
        monster.armor_class = 15
        panel: MonsterPanel = MonsterPanel(PrimaryWindow(), monster)
        assert panel._monster.armor_class == 15

    def test_total_hit_points(self) -> None:
        """Tests total hit points."""
        monster = Monster()
        monster.total_hit_points = 15
        panel: MonsterPanel = MonsterPanel(PrimaryWindow(), monster)
        assert panel._monster.total_hit_points == 15

    def test_current_hit_points(self) -> None:
        """Tests current hit points."""
        monster = Monster()
        monster.total_hit_points = 15
        panel: MonsterPanel = MonsterPanel(PrimaryWindow(), monster)
        assert panel._monster.current_hit_points == 15

    def test_speed(self) -> None:
        """Tests speed."""
        monster = Monster()
        monster.speed = 30
        panel: MonsterPanel = MonsterPanel(PrimaryWindow(), monster)
        assert panel._monster.speed == 30

    def test_name(self) -> None:
        """Tests name."""
        monster = Monster()
        monster.name = "Draco"
        panel: MonsterPanel = MonsterPanel(PrimaryWindow(), monster)
        assert panel._monster.name == "Draco"

    def test_meta(self) -> None:
        """Tests meta."""
        monster = Monster()
        monster.meta = "Draco"
        panel: MonsterPanel = MonsterPanel(PrimaryWindow(), monster)
        assert panel._monster.meta == "Draco"

    def test_challenge(self) -> None:
        """Tests challenge."""
        monster = Monster()
        monster.challenge = "10"
        panel: MonsterPanel = MonsterPanel(PrimaryWindow(), monster)
        assert panel._monster.challenge == "10"

    def test_adjusted_cr(self) -> None:
        """Tests adjusted cr."""
        monster = Monster()
        monster.cr = 10
        panel: MonsterPanel = MonsterPanel(PrimaryWindow(), monster)
        assert panel._monster.cr == 10

    def test_saving_throws(self) -> None:
        """Tests saving throws."""
        monster = Monster()
        monster.saving_throws = "10"
        panel: MonsterPanel = MonsterPanel(PrimaryWindow(), monster)
        assert panel._monster.saving_throws == "10"

    def test_skills(self) -> None:
        """Tests skills."""
        monster = Monster()
        monster.skills = "10"
        panel: MonsterPanel = MonsterPanel(PrimaryWindow(), monster)
        assert panel._monster.skills == "10"

    def test_senses(self) -> None:
        """Tests senses."""
        monster = Monster()
        monster.senses = "10"
        panel: MonsterPanel = MonsterPanel(PrimaryWindow(), monster)
        assert panel._monster.senses == "10"

    def test_languages(self) -> None:
        """Tests languages."""
        monster = Monster()
        monster.languages = "10"
        panel: MonsterPanel = MonsterPanel(PrimaryWindow(), monster)
        assert panel._monster.languages == "10"

    def test_damage_vulnerabilities(self) -> None:
        """Tests damage vulnerabilities."""
        monster = Monster()
        monster.damage_vulnerabilities = "Fire"
        panel: MonsterPanel = MonsterPanel(PrimaryWindow(), monster)
        assert panel._monster.damage_vulnerabilities == "Fire"

    def test_damage_resistances(self) -> None:
        """Tests damage resistances."""
        monster = Monster()
        monster.damage_resistances = "Fire"
        panel: MonsterPanel = MonsterPanel(PrimaryWindow(), monster)
        assert panel._monster.damage_resistances == "Fire"

    def test_damage_immunities(self) -> None:
        """Tests damage immunities."""
        monster = Monster()
        monster.damage_immunities = "Fire"
        panel: MonsterPanel = MonsterPanel(PrimaryWindow(), monster)
        assert panel._monster.damage_immunities == "Fire"

    def test_condition_immunities(self) -> None:
        """Tests condition immunities."""
        monster = Monster()
        monster.condition_immunities = "Sleep"
        panel: MonsterPanel = MonsterPanel(PrimaryWindow(), monster)
        assert panel._monster.condition_immunities == "Sleep"

    def test_traits(self) -> None:
        """Tests traits."""
        monster = Monster()
        monster.traits = "Trait"
        panel: MonsterPanel = MonsterPanel(PrimaryWindow(), monster)
        assert panel._monster.traits == "Trait"

    def test_actions(self) -> None:
        """Tests actions."""
        monster = Monster()
        monster.actions = "Actions"
        panel: MonsterPanel = MonsterPanel(PrimaryWindow(), monster)
        assert panel._monster.actions == "Actions"

    def test_legendary_actions(self) -> None:
        """Tests legendary actions."""
        monster = Monster()
        monster.legendary_actions = "Legendary Actions"
        panel: MonsterPanel = MonsterPanel(PrimaryWindow(), monster)
        assert panel._monster.legendary_actions == "Legendary Actions"
