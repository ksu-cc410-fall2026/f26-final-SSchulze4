"""Method for testing monster package.

Usage: Contains the method detailing tests for
monsters.py.

Author: Sean Schulze
Version: 0.1
"""

import pytest
from MonsterEncounter.monsterencounter.data.monsters.Monster import Monster
from MonsterEncounter.monsterencounter.data.enum.Difficulty import Difficulty


class TestMonster:
    """Testing monster."""

    def fake_monster(self) -> Monster:
        """Fake monster for testing use."""
        monster = Monster()
        monster.name = "Fake"
        monster.meta = "Small humanoid"
        monster.types = "Humanoid"
        monster.armor_class = 15
        monster.total_hit_points = 20
        monster.speed = 30

        monster.strength = 14
        monster.dexterity = 13
        monster.constitution = 12
        monster.intelligence = 10
        monster.wisdom = 8
        monster.charisma = 7

        monster.skills = "Skill +4"
        monster.senses = "Darkvision 60 ft."
        monster.languages = "Common, Fake"
        monster.challenge = "1 (200 XP)"
        monster.cr = 1.0
        monster.damage_immunities = "Poison"
        monster.condition_immunities = "Charmed"
        monster.traits = "Antimagic Susceptibility"
        monster.actions = "Multiattack"
        monster.damage_resistances = "Cold"
        monster.damage_vulnerabilities = "Fire"
        monster.legendary_actions = "Tail Attack"
        monster.saving_throws = "DEX +5, CON +10"

        return monster

    def test_initialize_with_base_values(self) -> None:
        """Init sets values."""
        monster = Monster()

        assert monster.name == ""
        assert monster.meta == ""
        assert monster.types == ""
        assert monster.armor_class == 0
        assert monster.total_hit_points == 0
        assert monster.current_hit_points == 0
        assert monster.speed == 0
        assert monster.strength == 0
        assert monster.dexterity == 0
        assert monster.constitution == 0
        assert monster.intelligence == 0
        assert monster.wisdom == 0
        assert monster.charisma == 0
        assert monster.skills == ""
        assert monster.senses == ""
        assert monster.languages == ""
        assert monster.challenge == ""
        assert monster.cr == 0.0
        assert monster.difficulty == Difficulty.NORMAL
        assert monster.damage_immunities == ""
        assert monster.condition_immunities == ""
        assert monster.traits == ""
        assert monster.actions == ""
        assert monster.damage_resistances == ""
        assert monster.damage_vulnerabilities == ""
        assert monster.legendary_actions == ""
        assert monster.saving_throws == ""

    def test_name(self) -> None:
        """Testing name setter/getter."""
        monster = Monster()

        assert monster.name == ""

        monster.name = "Fake"

        assert monster.name == "Fake"

    def test_meta(self) -> None:
        """Testing meta setter/getter."""
        monster = Monster()

        assert monster.meta == ""

        monster.meta = "Small humanoid"

        assert monster.meta == "Small humanoid"

    def test_types(self) -> None:
        """Testing types setter/getter."""
        monster = Monster()

        assert monster.types == ""

        monster.types = "Humanoid"

        assert monster.types == "Humanoid"

    def test_armor_class(self) -> None:
        """Testing armor class setter/getter."""
        monster = Monster()

        assert monster.armor_class == 0

        monster.armor_class = 15

        assert monster.armor_class == 15

    def test_speed(self) -> None:
        """Testing speed setter/getter."""
        monster = Monster()

        assert monster.speed == 0

        monster.speed = 30

        assert monster.speed == 30

    def test_strength(self) -> None:
        """Testing strength setter/getter."""
        monster = Monster()

        assert monster.strength == 0

        monster.strength = 14

        assert monster.strength == 14

    def test_dexterity(self) -> None:
        """Testing dexterity setter/getter."""
        monster = Monster()

        assert monster.dexterity == 0

        monster.dexterity = 12

        assert monster.dexterity == 12

    def test_constitution(self) -> None:
        """Testing constitution setter/getter."""
        monster = Monster()

        assert monster.constitution == 0

        monster.constitution = 13

        assert monster.constitution == 13

    def test_intelligence(self) -> None:
        """Testing intelligence setter/getter."""
        monster = Monster()

        assert monster.intelligence == 0

        monster.intelligence = 10

        assert monster.intelligence == 10

    def test_wisdom(self) -> None:
        """Testing wisdom setter/getter."""
        monster = Monster()

        assert monster.wisdom == 0

        monster.wisdom = 8

        assert monster.wisdom == 8

    def test_charisma(self) -> None:
        """Testing charisma setter/getter."""
        monster = Monster()

        assert monster.charisma == 0

        monster.charisma = 9

        assert monster.charisma == 9

    def test_skills(self) -> None:
        """Testing skills setter/getter."""
        monster = Monster()

        assert monster.skills == ""

        monster.skills = ["Skill +4"]

        assert monster.skills == ["Skill +4"]
        assert len(monster.skills) == 1

    def test_senses(self) -> None:
        """Testing senses setter/getter."""
        monster = Monster()

        assert monster.senses == ""

        monster.senses = ["Darkvision 60 ft."]

        assert monster.senses == ["Darkvision 60 ft."]
        assert len(monster.senses) == 1

    def test_languages(self) -> None:
        """Testing languages setter/getter."""
        monster = Monster()

        assert monster.languages == ""

        monster.languages = ["Common", "Fake"]

        assert monster.languages == ["Common", "Fake"]
        assert len(monster.languages) == 2

    def test_challenge(self) -> None:
        """Testing challenge setter/getter."""
        monster = Monster()

        assert monster.challenge == ""

        monster.challenge = "1 (200 XP)"

        assert monster.challenge == "1 (200 XP)"

    def test_cr(self) -> None:
        """Testing cr setter/getter."""
        monster = Monster()

        assert monster.cr == 0.0

        monster.cr = 1.0

        assert monster.cr == 1.0

    # Testing mods
    @pytest.mark.parametrize("strength, value", [(14, 2), (13, 1), (11, 0), (9, -1), (7, -2)])
    def test_strength_mod(self, strength: int, value: int) -> None:
        """Testing mod values."""
        monster = Monster()
        monster.strength = strength
        assert monster.strength_mod() == value

    @pytest.mark.parametrize("dexterity, value", [(14, 2), (13, 1), (11, 0), (9, -1), (7, -2)])
    def test_dexterity_mod(self, dexterity: int, value: int) -> None:
        """Testing mod values."""
        monster = Monster()
        monster.dexterity = dexterity
        assert monster.dexterity_mod() == value

    @pytest.mark.parametrize("con, value", [(14, 2), (13, 1), (11, 0), (9, -1), (7, -2)])
    def test_con_mod(self, con: int, value: int) -> None:
        """Testing mod values."""
        monster = Monster()
        monster.constitution = con
        assert monster.constitution_mod() == value

    @pytest.mark.parametrize("intelligence, value", [(14, 2), (13, 1), (11, 0), (9, -1), (7, -2)])
    def test_intelligence_mod(self, intelligence: int, value: int) -> None:
        """Testing mod values."""
        monster = Monster()
        monster.intelligence = intelligence
        assert monster.intelligence_mod() == value

    @pytest.mark.parametrize("wisdom, value", [(14, 2), (13, 1), (11, 0), (9, -1), (7, -2)])
    def test_wisdom_mod(self, wisdom: int, value: int) -> None:
        """Testing mod values."""
        monster = Monster()
        monster.wisdom = wisdom
        assert monster.wisdom_mod() == value

    @pytest.mark.parametrize("charisma, value", [(14, 2), (13, 1), (11, 0), (9, -1), (7, -2)])
    def test_charisma_mod(self, charisma: int, value: int) -> None:
        """Testing mod values."""
        monster = Monster()
        monster.charisma = charisma
        assert monster.charisma_mod() == value

    def test_saving_orig_stats_change_saved_stats(self) -> None:
        """Testing if saving original correctly."""
        monster = self.fake_monster()
        monster.save_original_stats()
        monster.armor_class = 20
        monster.total_hit_points = 50
        monster.strength = 20
        monster.cr = 5.0

        monster.difficulty = Difficulty.BOSS

        assert monster.armor_class == 17
        assert monster.total_hit_points == 30
        assert monster.strength == 16
        assert monster.cr == 3.0

    def test_base_difficulty(self) -> None:
        """Testing base difficulty."""
        monster = Monster()
        assert monster.difficulty == Difficulty.NORMAL

    def test_change_to_minion_difficulty(self) -> None:
        """Changes difficulty to minion."""
        monster = self.fake_monster()
        monster.save_original_stats()
        monster.difficulty = Difficulty.MINION
        assert monster.difficulty == Difficulty.MINION
        assert monster.armor_class == 13
        assert monster.total_hit_points == 10
        assert monster.current_hit_points == 10
        assert monster.strength == 12
        assert monster.dexterity == 11
        assert monster.constitution == 10
        assert monster.intelligence == 8
        assert monster.wisdom == 6
        assert monster.charisma == 5
        assert monster.cr == 0.125

    def test_change_to_boss_difficulty(self) -> None:
        """Changes difficulty to boss."""
        monster = self.fake_monster()
        monster.save_original_stats()
        monster.difficulty = Difficulty.BOSS
        assert monster.difficulty == Difficulty.BOSS
        assert monster.armor_class == 17
        assert monster.total_hit_points == 30
        assert monster.current_hit_points == 30
        assert monster.strength == 16
        assert monster.dexterity == 15
        assert monster.constitution == 14
        assert monster.intelligence == 12
        assert monster.wisdom == 10
        assert monster.charisma == 9
        assert monster.cr == 3.0

    def test_change_back_to_normal_difficulty(self) -> None:
        """Changes difficulty to normal."""
        monster = self.fake_monster()
        monster.save_original_stats()
        monster.difficulty = Difficulty.BOSS
        monster.difficulty = Difficulty.NORMAL
        assert monster.difficulty == Difficulty.NORMAL
        assert monster.armor_class == 15
        assert monster.total_hit_points == 20
        assert monster.current_hit_points == 20
        assert monster.strength == 14
        assert monster.dexterity == 13
        assert monster.constitution == 12
        assert monster.intelligence == 10
        assert monster.wisdom == 8
        assert monster.charisma == 7
        assert monster.cr == 1.0

    def test_minion_to_boss_difficulty(self) -> None:
        """Changes difficulty from minion to boss."""
        monster = self.fake_monster()
        monster.save_original_stats()
        monster.difficulty = Difficulty.MINION
        monster.difficulty = Difficulty.BOSS
        assert monster.difficulty == Difficulty.BOSS
        assert monster.armor_class == 17
        assert monster.total_hit_points == 30
        assert monster.current_hit_points == 30

    def test_same_difficulty_not_change_stats(self) -> None:
        """Changes same difficulty doesn't change stats."""
        monster = self.fake_monster()
        monster.save_original_stats()
        monster.difficulty = Difficulty.BOSS
        original_hp = monster.total_hit_points
        original_ac = monster.armor_class
        monster.difficulty = Difficulty.BOSS
        assert monster.total_hit_points == original_hp
        assert monster.armor_class == original_ac

    def test_string_rep(self) -> None:
        """Testing string rep."""
        monster = self.fake_monster()
        assert str(monster) == (
          "Name: Fake\n"
          "Difficulty: Normal\n"
          "CR: 1.0"
        )

    def test_monsters_are_same(self) -> None:
        """Testing if monsters are the same."""
        monster1 = self.fake_monster()
        monster2 = self.fake_monster()
        assert monster1 == monster2

    def test_different_monsters_not_same(self) -> None:
        """Different monsters are not the same."""
        monster1 = self.fake_monster()
        monster2 = self.fake_monster()
        monster1.name = "Faker * 2"
        assert monster1 != monster2

    def test_monsters_different_attr_not_same(self) -> None:
        """Testing if monsters with different attr not same."""
        monster1 = self.fake_monster()
        monster2 = self.fake_monster()
        monster2.save_original_stats()
        monster2.difficulty = Difficulty.BOSS
        assert monster1 != monster2

    def test_damage_immunities(self) -> None:
        """Testing damage immunities setter/getter."""
        monster = Monster()

        assert monster.damage_immunities == ""

        monster.damage_immunities = "Fire, Poison"

        assert monster.damage_immunities == "Fire, Poison"

    def test_condition_immunities(self) -> None:
        """Testing condition immunities setter/getter."""
        monster = Monster()

        assert monster.condition_immunities == ""

        monster.condition_immunities = "Charmed, Frightened"

        assert monster.condition_immunities == "Charmed, Frightened"

    def test_traits(self) -> None:
        """Testing traits setter/getter."""
        monster = Monster()

        assert monster.traits == ""

        monster.traits = "Antimagic Susceptibility"

        assert monster.traits == "Antimagic Susceptibility"

    def test_actions(self) -> None:
        """Testing actions setter/getter."""
        monster = Monster()

        assert monster.actions == ""

        monster.actions = "Multiattack"

        assert monster.actions == "Multiattack"

    def test_damage_resistances(self) -> None:
        """Testing damage resistances setter/getter."""
        monster = Monster()

        assert monster.damage_resistances == ""

        monster.damage_resistances = "Cold, Fire"

        assert monster.damage_resistances == "Cold, Fire"

    def test_damage_vulnerabilities(self) -> None:
        """Testing damage vulnerabilities setter/getter."""
        monster = Monster()

        assert monster.damage_vulnerabilities == ""

        monster.damage_vulnerabilities = "Radiant"

        assert monster.damage_vulnerabilities == "Radiant"

    def test_legendary_actions(self) -> None:
        """Testing legendary actions setter/getter."""
        monster = Monster()

        assert monster.legendary_actions == ""

        monster.legendary_actions = "Tail Attack"

        assert monster.legendary_actions == "Tail Attack"

    def test_saving_throws(self) -> None:
        """Testing saving throws setter/getter."""
        monster = Monster()

        assert monster.saving_throws == ""

        monster.saving_throws = "DEX +5, CON +10"

        assert monster.saving_throws == "DEX +5, CON +10"

    def test_difficulty_without_saved_stats(self) -> None:
        """Testing difficulty change without saved stats."""
        monster = self.fake_monster()

        with pytest.raises(ValueError):
            monster.difficulty = Difficulty.BOSS

    def test_monsters_different_traits_not_same(self) -> None:
        """Testing if monsters with different traits are not the same."""
        monster1 = self.fake_monster()
        monster2 = self.fake_monster()

        monster2.traits = "Different Trait"

        assert monster1 != monster2

    def test_current_hit_points(self) -> None:
        """Testing getter and setter."""
        monster = self.fake_monster()
        assert monster.current_hit_points == 20
        monster.current_hit_points = 10
        assert monster.current_hit_points == 10

    def test_current_hit_points_cant_go_over_total(self) -> None:
        """Testing current HP can't go over total."""
        monster = self.fake_monster()
        monster.current_hit_points = 100
        assert monster.current_hit_points == 20

    def test_current_hit_points_not_negative(self) -> None:
        """Testing current HP can't be negative."""
        monster = self.fake_monster()
        monster.current_hit_points = -10
        assert monster.current_hit_points == 20

    def test_current_hit_points_zero(self) -> None:
        """Testing can be zero."""
        monster = self.fake_monster()
        monster.current_hit_points = 0
        assert monster.current_hit_points == 0

    def test_total_hp_sets_current_hp(self) -> None:
        """Testing total HP sets current HP."""
        monster = self.fake_monster()
        monster.total_hit_points = 100
        assert monster.total_hit_points == 100
        assert monster.current_hit_points == 100

    def test_current_hp_without_total_hp(self) -> None:
        """Tests if current will assign with a total of None."""
        monster = Monster()
        monster.current_hit_points = 10
        assert monster.current_hit_points == 0
