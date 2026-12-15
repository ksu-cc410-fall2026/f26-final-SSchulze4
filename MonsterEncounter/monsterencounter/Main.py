"""Main Class.

Author: Sean Schulze
Version: 0.1
"""
from typing import List
from MonsterEncounter.monsterencounter.gui.PrimaryWindow import PrimaryWindow


class Main:
    """Main Class."""

    @staticmethod
    def main(args: List[str]) -> None:
        """Main method."""
        PrimaryWindow().mainloop()
