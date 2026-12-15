"""Method for testing MonsterList package.

Usage: Contains unit tests for MonsterList.

Author: Sean Schulze
Version: 0.1
"""

from unittest.mock import patch, MagicMock
from typing import List, Dict
from MonsterEncounter.monsterencounter.data.monsters.Monster import Monster
from MonsterEncounter.monsterencounter.data.monsters.MonsterList import MonsterList


class TestMonsterList:
    """Class for unit tests of MonsterList."""

    def sample(self) -> List[Dict]:
        """Returns sample monster data."""
        return [
            {
                "name": "Aboleth",
                "meta": "Large aberration, lawful evil",
                "Armor Class": "17 (Natural Armor)",
                "Hit Points": "135 (18d10 + 36)",
                "Speed": "10 ft.",
                "STR": "21",
                "DEX": "9",
                "CON": "15",
                "INT": "18",
                "WIS": "15",
                "CHA": "18",
                "Saving Throws": "CON +6, INT +8, WIS +6",
                "Skills": "History +12, Perception +10",
                "Senses": "Darkvision 120 ft.",
                "Languages": "Deep Speech, Telepathy 120 ft.",
                "Challenge": "10 (5,900 XP)",
                "Traits": "Amphibious",
                "Actions": "Tentacle",
                "Legendary Actions": "Detect"
            },
            {
                "name": "Acolyte",
                "meta": "Medium humanoid, any",
                "Armor Class": "10",
                "Hit Points": "9 (2d8)",
                "Speed": "30 ft.",
                "STR": "10",
                "DEX": "10",
                "CON": "10",
                "INT": "10",
                "WIS": "14",
                "CHA": "11",
                "Skills": "Medicine +4, Religion +2",
                "Senses": "Passive Perception 12",
                "Languages": "Common",
                "Challenge": "1/4 (50 XP)"
            },
            {
                "name": "Adult Copper Dragon",
                "meta": "Huge dragon, chaotic good",
                "Armor Class": "18 (Natural Armor)",
                "Hit Points": "184 (16d12 + 80)",
                "Speed": "40 ft., climb 40 ft., fly 80 ft. ",
                "STR": "23",
                "STR_mod": "(+6)",
                "DEX": "12",
                "DEX_mod": "(+1)",
                "CON": "21",
                "CON_mod": "(+5)",
                "INT": "18",
                "INT_mod": "(+4)",
                "WIS": "15",
                "WIS_mod": "(+2)",
                "CHA": "17",
                "CHA_mod": "(+3)",
                "Saving Throws": "DEX +6, CON +10, WIS +7, CHA +8",
                "Skills": "Deception +8, Perception +12, Stealth +6",
                "Damage Vulnerabilities": "Fire",
                "Damage Immunities": "Acid",
                "Damage Resistances": "Lightning",
                "Condition Immunities": "Charmed",
                "Senses": "Blindsight 60 ft., Darkvision 120 ft.,  Passive Perception 22",
                "Languages": "Common, Draconic",
                "Challenge": "14 (11,500 XP)",
                "Traits": "<p><em><strong>Legendary Resistance (3/Day)</strong></em>",
                "Actions": "<p><em><strong>Successful Save.</strong></em> The dragon hits.</p>",
                "Legendary Actions": "<p>The dragon can take",
                "img_url": "https://media-waterdeep.cursecdn.com/avatars/thumbnails/0/22/1000/1000/636238956325913912.jpeg"
            }
        ]

    def fake_monster_list(self, monsters: List[Dict]) -> MonsterList:
        """Creates a mocked monsterlist json."""
        with patch("json.load", return_value=monsters):
            return MonsterList()

    def test_monster_name(self) -> None:
        """Unit test for monster's names."""
        monster_list: MonsterList = self.fake_monster_list(self.sample())
        assert monster_list.monsters[0].name == "Aboleth"
        assert monster_list.monsters[1].name == "Acolyte"

    def test_monster_list_meta(self) -> None:
        """Unit test for monster's metas."""
        monster_list: MonsterList = self.fake_monster_list(self.sample())
        assert monster_list.monsters[0].meta == "Large aberration, lawful evil"
        assert monster_list.monsters[1].meta == "Medium humanoid, any"

    def test_monster_list_types(self) -> None:
        """Unit test for monster's types."""
        monster_list: MonsterList = self.fake_monster_list(self.sample())
        assert monster_list.monsters[0].types == "aberration"
        assert monster_list.monsters[1].types == "humanoid"

    def test_monster_list_armor_class(self) -> None:
        """Unit test for monster's armor class."""
        monster_list: MonsterList = self.fake_monster_list(self.sample())
        assert monster_list.monsters[0].armor_class == 17
        assert monster_list.monsters[1].armor_class == 10

    def test_monster_list_total_hit_points(self) -> None:
        """Unit test for monster's total hit points."""
        monster_list: MonsterList = self.fake_monster_list(self.sample())
        assert monster_list.monsters[0].total_hit_points == 135
        assert monster_list.monsters[1].total_hit_points == 9

    def test_monster_list_speed(self) -> None:
        """Unit test for monster's speed."""
        monster_list: MonsterList = self.fake_monster_list(self.sample())
        assert monster_list.monsters[0].speed == 10
        assert monster_list.monsters[1].speed == 30

    def test_monster_list_core_stats(self) -> None:
        """Unit test for monster's core stats."""
        monster_list: MonsterList = self.fake_monster_list(self.sample())
        assert monster_list.monsters[0].strength == 21
        assert monster_list.monsters[0].dexterity == 9
        assert monster_list.monsters[0].constitution == 15
        assert monster_list.monsters[0].intelligence == 18
        assert monster_list.monsters[0].wisdom == 15
        assert monster_list.monsters[0].charisma == 18
        assert monster_list.monsters[1].strength == 10
        assert monster_list.monsters[1].dexterity == 10
        assert monster_list.monsters[1].constitution == 10
        assert monster_list.monsters[1].intelligence == 10
        assert monster_list.monsters[1].wisdom == 14
        assert monster_list.monsters[1].charisma == 11

    def test_monster_list_skills(self) -> None:
        """Unit test for monster's skills."""
        monster_list: MonsterList = self.fake_monster_list(self.sample())
        assert monster_list.monsters[0].skills == "History +12, Perception +10"
        assert monster_list.monsters[1].skills == "Medicine +4, Religion +2"

    def test_monster_list_senses(self) -> None:
        """Unit test for monster's senses."""
        monster_list: MonsterList = self.fake_monster_list(self.sample())
        assert monster_list.monsters[0].senses == "Darkvision 120 ft."
        assert monster_list.monsters[1].senses == "Passive Perception 12"

    def test_monster_list_languages(self) -> None:
        """Unit test for monster's languages."""
        monster_list: MonsterList = self.fake_monster_list(self.sample())
        assert monster_list.monsters[0].languages == "Deep Speech, Telepathy 120 ft."
        assert monster_list.monsters[1].languages == "Common"

    def test_monster_list_damage_vulnerabilities(self) -> None:
        """Unit test for monster's damage vulnerabilities."""
        monster_list: MonsterList = self.fake_monster_list(self.sample())
        assert monster_list.monsters[0].damage_vulnerabilities == ""
        assert monster_list.monsters[1].damage_vulnerabilities == ""
        assert monster_list.monsters[2].damage_vulnerabilities == "Fire"

    def test_monster_list_damage_resistances(self) -> None:
        """Unit test for monster's damage resistances."""
        monster_list: MonsterList = self.fake_monster_list(self.sample())
        assert monster_list.monsters[0].damage_resistances == ""
        assert monster_list.monsters[1].damage_resistances == ""
        assert monster_list.monsters[2].damage_resistances == "Lightning"

    def test_monster_list_damage_immunities(self) -> None:
        """Unit test for monster's damage immunities."""
        monster_list: MonsterList = self.fake_monster_list(self.sample())
        assert monster_list.monsters[0].damage_immunities == ""
        assert monster_list.monsters[1].damage_immunities == ""
        assert monster_list.monsters[2].damage_immunities == "Acid"

    def test_monster_list_condition_immunities(self) -> None:
        """Unit test for monster's condition immunities."""
        monster_list: MonsterList = self.fake_monster_list(self.sample())
        assert monster_list.monsters[0].condition_immunities == ""
        assert monster_list.monsters[1].condition_immunities == ""
        assert monster_list.monsters[2].condition_immunities == "Charmed"

    def test_monster_list_traits(self) -> None:
        """Unit test for monster's traits."""
        monster_list: MonsterList = self.fake_monster_list(self.sample())
        assert monster_list.monsters[0].traits == "Amphibious"
        assert monster_list.monsters[1].traits == ""
        assert monster_list.monsters[2].traits == "Legendary Resistance (3/Day)"

    def test_monster_list_actions(self) -> None:
        """Unit test for monster's actions."""
        monster_list: MonsterList = self.fake_monster_list(self.sample())
        assert monster_list.monsters[0].actions == "Tentacle"
        assert monster_list.monsters[1].actions == ""
        assert monster_list.monsters[2].actions == "Successful Save. The dragon hits."

    def test_monster_list_legendary_actions(self) -> None:
        """Unit test for monster's legendary actions."""
        monster_list: MonsterList = self.fake_monster_list(self.sample())
        assert monster_list.monsters[0].legendary_actions == "Detect"
        assert monster_list.monsters[1].legendary_actions == ""
        assert monster_list.monsters[2].legendary_actions == "The dragon can take"

    def test_monster_list_saving_throws(self) -> None:
        """Unit test for monster's saving throws."""
        monster_list: MonsterList = self.fake_monster_list(self.sample())
        assert monster_list.monsters[0].saving_throws == "CON +6, INT +8, WIS +6"
        assert monster_list.monsters[1].saving_throws == ""
        assert monster_list.monsters[2].saving_throws == "DEX +6, CON +10, WIS +7, CHA +8"

    def test_monster_list_challenge(self) -> None:
        """Unit test for monster's challenge."""
        monster_list: MonsterList = self.fake_monster_list(self.sample())
        assert monster_list.monsters[0].challenge == "10 (5,900 XP)"
        assert monster_list.monsters[1].challenge == "1/4 (50 XP)"
        assert monster_list.monsters[2].challenge == "14 (11,500 XP)"

    def test_monster_list_cr(self) -> None:
        """Unit test for monster's cr."""
        monster_list: MonsterList = self.fake_monster_list(self.sample())
        assert monster_list.monsters[0].cr == 10.0
        assert monster_list.monsters[1].cr == 0.25
        assert monster_list.monsters[2].cr == 14.0

    def test_monster_list_iter(self) -> None:
        """Unit test for monster's list of names are correct and in order."""
        monster_list: MonsterList = self.fake_monster_list(self.sample())
        monster1: Monster = MagicMock(spec=Monster)
        monster2: Monster = MagicMock(spec=Monster)
        monster3: Monster = MagicMock(spec=Monster)
        monster1.name = "Aboleth"
        monster2.name = "Acolyte"
        monster3.name = "Adult Copper Dragon"
        monster_list._monsters = [monster1, monster2, monster3]
        name: List[str] = []
        for x in monster_list:
            name.append(x.name)
        assert name == ["Aboleth", "Acolyte", "Adult Copper Dragon"]

    def test_monster_list_len_populated(self) -> None:
        """Unit test for monster's list populated."""
        monster_list: MonsterList = self.fake_monster_list(self.sample())
        assert len(monster_list) == 3

    def test_monster_list_len_not_populated(self) -> None:
        """Unit test for monster's list unpopulated."""
        monster_list: MonsterList = self.fake_monster_list([])
        assert len(monster_list) == 0
        assert monster_list == []
