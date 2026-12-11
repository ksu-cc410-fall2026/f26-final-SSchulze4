"""Method for the monster package.

Usage: Contains the method detailing the creation
of monsters.

Author: Sean Schulze
Version: 0.1
"""

from typing import Dict
from MonsterEncounter.monsterencounter.data.enum.Difficulty import Difficulty


class Monster():
    """Class details for each Monster.

    Contains vars for:
        "name": str
        "meta": str
        "type": str
        "Armor Class": int
        "Hit Points": int
        "Speed": int
        "STR": int
        "STR_mod": int
        "DEX": "10",
        "DEX_mod": "(+0)",
        "CON": "10",
        "CON_mod": "(+0)",
        "INT": "10",
        "INT_mod": "(+0)",
        "WIS": "14",
        "WIS_mod": "(+2)",
        "CHA": "11",
        "CHA_mod": "(+0)",
        "Skills": "Medicine +4, Religion +2",
        "Senses": "Passive Perception 12",
        "Languages": "Any one language (usually Common)",
        "Challenge": "1/4 (50 XP)",
        "Damage Vulnerabilities": "Fire",
        "Damage Immunities": "Acid",
        "Damage Resistances": "Lightning",
        "Condition Immunities": "Charmed",
        "Traits": "<p><em><strong>Legendary Resistance (3/Day)</strong></em>",
        "Actions": "<p><em><stronlf with a successful save.</p>",
        "Legendary Actions": "<p>The dragon can take",
        And a print method to show the order.
    """

    def __init__(self) -> None:
        """Initialization method.

        Initializes the first instance of the Monster
        with it's base values with no special variables
        active.
        """
        self.__name: str = ""
        self.__meta: str = ""
        self.__types: str = ""
        self.__armor_class: int = 0
        self.__total_hit_points: int = 0
        self.__current_hit_points: int = 0
        self.__speed: int = 0
        self.__strength: int = 0
        self.__dexterity: int = 0
        self.__constitution: int = 0
        self.__intelligence: int = 0
        self.__wisdom: int = 0
        self.__charisma: int = 0
        self.__skills: str = ""
        self.__senses: str = ""
        self.__languages: str = ""
        self.__challenge: str = ""
        self.__cr: float = 0.0
        self.__difficulty: Difficulty = Difficulty.NORMAL
        self.__original_stats: Dict = {}
        self.__damage_immunities: str = ""
        self.__condition_immunities: str = ""
        self.__traits: str = ""
        self.__actions: str = ""
        self.__damage_resistances: str = ""
        self.__damage_vulnerabilities: str = ""
        self.__legendary_actions: str = ""
        self.__saving_throws: str = ""

    @property
    def name(self) -> str:
        """Returns the name value."""
        return self.__name

    @name.setter
    def name(self, value: str) -> None:
        """Changes the name value."""
        self.__name = value

    @property
    def meta(self) -> str:
        """Returns the meta value."""
        return self.__meta

    @meta.setter
    def meta(self, value: str) -> None:
        """Changes the meta value."""
        self.__meta = value

    @property
    def types(self) -> str:
        """Returns the types value."""
        return self.__types

    @types.setter
    def types(self, value: str) -> None:
        """Changes the types value."""
        self.__types = value

    @property
    def armor_class(self) -> int:
        """Returns the armor class value."""
        return self.__armor_class

    @armor_class.setter
    def armor_class(self, value: int) -> None:
        """Changes the armor class value."""
        self.__armor_class = value

    @property
    def total_hit_points(self) -> int:
        """Returns the total_hit_points value."""
        return self.__total_hit_points

    @total_hit_points.setter
    def total_hit_points(self, value: int) -> None:
        """Changes the total_hit_points value.

        Should also set current hit points on creation.
        """
        self.__total_hit_points = value
        self.__current_hit_points = value

    @property
    def current_hit_points(self) -> int:
        """Returns the current_hit_points value."""
        return self.__current_hit_points

    @current_hit_points.setter
    def current_hit_points(self, value: int) -> None:
        """Changes the current_hit_points value.

        Checks whether the value is equal to or less than total.
        """
        if 0 <= value <= self.__total_hit_points:
            self.__current_hit_points = value

    @property
    def speed(self) -> int:
        """Returns the speed value."""
        return self.__speed

    @speed.setter
    def speed(self, value: int) -> None:
        """Changes the speed value."""
        self.__speed = value

    @property
    def strength(self) -> int:
        """Returns the strength value."""
        return self.__strength

    @strength.setter
    def strength(self, value: int) -> None:
        """Changes the strength value."""
        self.__strength = value

    def strength_mod(self) -> int:
        """Gets the strength mod."""
        if self.__strength is not None:
            return (self.__strength - 10) // 2
        else:
            return 0

    @property
    def dexterity(self) -> int:
        """Returns the dexterity value."""
        return self.__dexterity

    @dexterity.setter
    def dexterity(self, value: int) -> None:
        """Changes the dexterity value."""
        self.__dexterity = value

    def dexterity_mod(self) -> int:
        """Gets the dex mod."""
        if self.__dexterity is not None:
            return (self.__dexterity - 10) // 2
        else:
            return 0

    @property
    def constitution(self) -> int:
        """Returns the constitution value."""
        return self.__constitution

    @constitution.setter
    def constitution(self, value: int) -> None:
        """Changes the constitution value."""
        self.__constitution = value

    def constitution_mod(self) -> int:
        """Gets the con mod."""
        if self.__constitution is not None:
            return (self.__constitution - 10) // 2
        else:
            return 0

    @property
    def intelligence(self) -> int:
        """Returns the intelligence value."""
        return self.__intelligence

    @intelligence.setter
    def intelligence(self, value: int) -> None:
        """Changes the intelligence value."""
        self.__intelligence = value

    def intelligence_mod(self) -> int:
        """Gets the intelligence mod."""
        if self.__intelligence is not None:
            return (self.__intelligence - 10) // 2
        else:
            return 0

    @property
    def wisdom(self) -> int:
        """Returns the wisdom value."""
        return self.__wisdom

    @wisdom.setter
    def wisdom(self, value: int) -> None:
        """Changes the wisdom value."""
        self.__wisdom = value

    def wisdom_mod(self) -> int:
        """Gets the wisdom mod."""
        if self.__wisdom is not None:
            return (self.__wisdom - 10) // 2
        else:
            return 0

    @property
    def charisma(self) -> int:
        """Returns the charisma value."""
        return self.__charisma

    @charisma.setter
    def charisma(self, value: int) -> None:
        """Changes the charisma value."""
        self.__charisma = value

    def charisma_mod(self) -> int:
        """Gets the charisma mod."""
        if self.__charisma is not None:
            return (self.__charisma - 10) // 2
        else:
            return 0

    @property
    def skills(self) -> str:
        """Returns the skills value."""
        return self.__skills

    @skills.setter
    def skills(self, value: str) -> None:
        """Changes the skills value."""
        self.__skills = value

    @property
    def senses(self) -> str:
        """Returns the senses value."""
        return self.__senses

    @senses.setter
    def senses(self, value: str) -> None:
        """Changes the senses value."""
        self.__senses = value

    @property
    def languages(self) -> str:
        """Returns the languages value."""
        return self.__languages

    @languages.setter
    def languages(self, value: str) -> None:
        """Changes the languages value."""
        self.__languages = value

    @property
    def challenge(self) -> str:
        """Returns the challenge value."""
        return self.__challenge

    @challenge.setter
    def challenge(self, value: str) -> None:
        """Changes the challenge value."""
        self.__challenge = value

    @property
    def cr(self) -> float:
        """Returns the cr value."""
        return self.__cr

    @cr.setter
    def cr(self, value: float) -> None:
        """Changes the cr value."""
        self.__cr = value

    @property
    def damage_immunities(self) -> str:
        """Returns the damage immunities value."""
        return self.__damage_immunities

    @damage_immunities.setter
    def damage_immunities(self, value: str) -> None:
        """Changes the damage immunities value."""
        self.__damage_immunities = value

    @property
    def condition_immunities(self) -> str:
        """Returns the condition immunities value."""
        return self.__condition_immunities

    @condition_immunities.setter
    def condition_immunities(self, value: str) -> None:
        """Changes the condition immunities value."""
        self.__condition_immunities = value

    @property
    def traits(self) -> str:
        """Returns the traits value."""
        return self.__traits

    @traits.setter
    def traits(self, value: str) -> None:
        """Changes the traits value."""
        self.__traits = value

    @property
    def actions(self) -> str:
        """Returns the actions value."""
        return self.__actions

    @actions.setter
    def actions(self, value: str) -> None:
        """Changes the actions value."""
        self.__actions = value

    @property
    def damage_resistances(self) -> str:
        """Returns the damage resistances value."""
        return self.__damage_resistances

    @damage_resistances.setter
    def damage_resistances(self, value: str) -> None:
        """Changes the damage resistances value."""
        self.__damage_resistances = value

    @property
    def damage_vulnerabilities(self) -> str:
        """Returns the damage vulnerabilities value."""
        return self.__damage_vulnerabilities

    @damage_vulnerabilities.setter
    def damage_vulnerabilities(self, value: str) -> None:
        """Changes the damage vulnerabilities value."""
        self.__damage_vulnerabilities = value

    def save_original_stats(self) -> None:
        """Saves the monster's original statistics."""
        self.__original_stats = {"armor_class": self.__armor_class,
                                 "hit_points": self.__total_hit_points,
                                 "strength": self.__strength,
                                 "dexterity": self.__dexterity,
                                 "constitution": self.__constitution,
                                 "intelligence": self.__intelligence,
                                 "wisdom": self.__wisdom,
                                 "charisma": self.__charisma,
                                 "cr": self.__cr}

    @property
    def difficulty(self) -> Difficulty:
        """Return difficulty setting."""
        return self.__difficulty

    @difficulty.setter
    def difficulty(self, value: Difficulty) -> None:
        """Changes difficulty and stats."""
        if value == self.__difficulty:
            return
        if not self.__original_stats:
            raise ValueError
        modifier: float = 0.0
        stater: int = 0
        if value == Difficulty.MINION:
            modifier = 0.5
            stater = -2
        elif value == Difficulty.NORMAL:
            modifier = 1.0
        elif value == Difficulty.BOSS:
            modifier = 1.5
            stater = 2

        self.__armor_class = self.__original_stats["armor_class"] + stater
        self.total_hit_points = round(self.__original_stats["hit_points"] * modifier)
        self.__current_hit_points = self.__total_hit_points
        self.__strength = self.__original_stats["strength"] + stater
        self.__dexterity = self.__original_stats["dexterity"] + stater
        self.__constitution = self.__original_stats["constitution"] + stater
        self.__intelligence = self.__original_stats["intelligence"] + stater
        self.__wisdom = self.__original_stats["wisdom"] + stater
        self.__charisma = self.__original_stats["charisma"] + stater
        self.__cr = self.__original_stats["cr"] + stater
        if self.__cr <= 0:
            self.__cr = 0.125
        self.__difficulty = value

    @property
    def legendary_actions(self) -> str:
        """Returns the legendary actions value."""
        return self.__legendary_actions

    @legendary_actions.setter
    def legendary_actions(self, value: str) -> None:
        """Changes the legendary actions value."""
        self.__legendary_actions = value

    @property
    def saving_throws(self) -> str:
        """Returns the saving throws value."""
        return self.__saving_throws

    @saving_throws.setter
    def saving_throws(self, value: str) -> None:
        """Changes the saving throws value."""
        self.__saving_throws = value

    def __str__(self) -> str:
        """To string method.

        Returns a string for a monster name, difficulty, and cr.

        Return:
            String.
        """
        return (f"Name: {self.__name}\n"
                f"Difficulty: {self.__difficulty}\n"
                f"CR: {self.__cr}")

    def __eq__(self, value: object) -> bool:
        """Equal method.

        Checks if the current instance is a dublicate of
        a given Chess object. Returning true if yes and
        false for no.

        Args:
            value: object of the Chess class.

        Return:
            True: If all values match for both instances.
            False: Not all values match for both instances.
        """
        if isinstance(value, Monster):
            return (self.__name == value.name and
                    self.__meta == value.meta and
                    self.__types == value.types and
                    self.__armor_class == value.armor_class and
                    self.__total_hit_points == value.total_hit_points and
                    self.__current_hit_points == value.current_hit_points and
                    self.__speed == value.speed and
                    self.__strength == value.strength and
                    self.__dexterity == value.dexterity and
                    self.__constitution == value.constitution and
                    self.__intelligence == value.intelligence and
                    self.__wisdom == value.wisdom and
                    self.__charisma == value.charisma and
                    self.__skills == value.skills and
                    self.__senses == value.senses and
                    self.__languages == value.languages and
                    self.__challenge == value.challenge and
                    self.__cr == value.cr and
                    self.__difficulty == value.difficulty and
                    self.__damage_immunities == value.damage_immunities and
                    self.__condition_immunities == value.condition_immunities and
                    self.__traits == value.traits and
                    self.__actions == value.actions and
                    self.__damage_resistances == value.damage_resistances and
                    self.__damage_vulnerabilities == value.damage_vulnerabilities and
                    self.__legendary_actions == value.legendary_actions and
                    self.__saving_throws == value.saving_throws)
        else:
            return False
