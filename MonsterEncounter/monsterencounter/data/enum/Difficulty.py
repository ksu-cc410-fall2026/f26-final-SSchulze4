"""Method for the enums package.

Usage: Contains the method detailing enums
for the difficulty type.

Author: Sean Schulze
Version: 0.1
"""

from enum import Enum


class Difficulty(str, Enum):
    """Difficulty enum.

    Enums for minion, normal, and boss.
    Return functions.
    """

    MINION = "Minion"
    NORMAL = "Normal"
    BOSS = "Boss"

    def __str__(self) -> str:
        """Return string."""
        return str(self.value)

    def __repr__(self) -> str:
        """Return string."""
        return str(self)
