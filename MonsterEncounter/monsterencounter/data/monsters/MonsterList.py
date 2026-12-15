"""Database for monster objects.

Author: Sean Schulze
Version: 0.1
"""
import json
from typing import Iterable, Iterator, List, Dict, Any
from MonsterEncounter.monsterencounter.data.monsters.Monster import Monster


class MonsterList(Iterable[Monster]):
    """List for monster objects."""

    def __init__(self) -> None:
        """Constructor."""
        with open('srd_5e_monsters.json') as file:
            array: List[Dict[str, Any]] = json.load(file)
        self._monsters: List[Monster] = list()
        for item in array:
            monster: Monster = Monster()
            value: str = item["name"]
            monster.name = value
            value = item["meta"]
            monster.meta = value
            if monster.meta is not None:
                value = monster.meta.split()[1].strip(",")
            monster.types = value
            num: int = int(item["Armor Class"].split()[0])
            monster.armor_class = num
            num = int(item["Hit Points"].split()[0])
            monster.total_hit_points = num
            num = int(item["Speed"].split()[0])
            monster.speed = num

            num = int(item["STR"])
            monster.strength = num
            num = int(item["DEX"])
            monster.dexterity = num
            num = int(item["CON"])
            monster.constitution = num
            num = int(item["INT"])
            monster.intelligence = num
            num = int(item["WIS"])
            monster.wisdom = num
            num = int(item["CHA"])
            monster.charisma = num

            if item.get("Skills"):
                value = item.get("Skills", "")
                monster.skills = value
            if item.get("Senses"):
                value = item.get("Senses", "")
                monster.senses = value
            if item.get("Languages"):
                value = item.get("Languages", "")
                monster.languages = value
            if item.get("Damage Vulnerabilities"):
                value = item.get("Damage Vulnerabilities", "")
                monster.damage_vulnerabilities = value
            if item.get("Damage Resistances"):
                value = item.get("Damage Resistances", "")
                monster.damage_resistances = value
            if item.get("Damage Immunities"):
                value = item.get("Damage Immunities", "")
                monster.damage_immunities = value
            if item.get("Condition Immunities"):
                value = item.get("Condition Immunities", "")
                monster.condition_immunities = value
            if item.get("Traits"):
                value = item.get("Traits", "")
                value = value.replace("<p>", "").replace("</p>", "")
                value = value.replace("<em>", "").replace("</em>", "")
                value = value.replace("<strong>", "").replace("</strong>", "")
                monster.traits = value
            if item.get("Actions"):
                value = item.get("Actions", "")
                value = value.replace("<p>", "").replace("</p>", "")
                value = value.replace("<em>", "").replace("</em>", "")
                value = value.replace("<strong>", "").replace("</strong>", "")
                monster.actions = value
            if item.get("Legendary Actions"):
                value = item.get("Legendary Actions", "")
                value = value.replace("<p>", "").replace("</p>", "")
                value = value.replace("<em>", "").replace("</em>", "")
                value = value.replace("<strong>", "").replace("</strong>", "")
                monster.legendary_actions = value
            if item.get("Saving Throws"):
                value = item.get("Saving Throws", "")
                monster.saving_throws = value

            value = item["Challenge"]
            monster.challenge = value

            value = item["Challenge"].split()[0]
            cr_value = value

            if "/" in cr_value:
                numerator, denominator = cr_value.split("/")
                monster.cr = float(numerator) / float(denominator)
            else:
                monster.cr = float(cr_value)

            monster.save_original_stats()
            self._monsters.append(monster)

    def __iter__(self) -> Iterator[Monster]:
        """Returns iterator of monster."""
        return iter(self._monsters)

    def __len__(self) -> int:
        """Returns length of monster."""
        return len(self._monsters)

    @property
    def monsters(self) -> List[Monster]:
        """Returns list of monsters."""
        return self._monsters

    def __getitem__(self, index: int) -> Monster:
        """Gets monster from index."""
        return self._monsters[index]

    def __eq__(self, other: object) -> bool:
        """Compares list to monster given."""
        if isinstance(other, list):
            return self._monsters == other
        if isinstance(other, MonsterList):
            return self._monsters == other._monsters
        return NotImplemented
