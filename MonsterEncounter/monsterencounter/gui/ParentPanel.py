"""Parent Panel.

Abstract.

Author: Sean Schulze
Version: 0.1
"""
from abc import ABC, abstractmethod
from MonsterEncounter.monsterencounter.data.monsters.Monster import Monster
from typing import List


class ParentPanel(ABC):
    """Parent Panel."""

    @classmethod
    def __subclasshook__(cls, subclass: type) -> bool:
        """Checking if it inherits."""
        if cls is ParentPanel:
            callables: List[str] = ["save_monster", "load_order_panel"]
            ret: bool = True
            for call in callables:
                ret = ret and (hasattr(subclass, call) and
                               callable(getattr(subclass, call)))
            return ret
        else:
            return NotImplemented

    @abstractmethod
    def load_order_panel(self) -> None:
        """Abstract method."""
        raise NotImplementedError

    @abstractmethod
    def save_monster(self, Monster: Monster) -> None:
        """Abstract method."""
        raise NotImplementedError
