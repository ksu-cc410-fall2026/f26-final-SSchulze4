"""Primary Window.

Class that represents the main GUI window.
It should contain two panels - a main panel and a sidebar panel.
It should also contain two methods: one to load a particular
panel into the main panel, and another to load the order screen
into the main panel.

Author: Sean Schulze
Version: 0.1
"""
import tkinter as tk
from MonsterEncounter.monsterencounter.gui.ParentPanel import ParentPanel
from MonsterEncounter.monsterencounter.gui.MenuPanel import MenuPanel
from MonsterEncounter.monsterencounter.gui.OrderPanel import OrderPanel
from MonsterEncounter.monsterencounter.data.encounter.Encounter import Encounter
from MonsterEncounter.monsterencounter.data.monsters.Monster import Monster


class PrimaryWindow(tk.Tk, ParentPanel):
    """Main window housing the order and interactive parts."""

    def __init__(self) -> None:
        """Init."""
        tk.Tk.__init__(self)
        self.minsize(width=1100, height=600)
        self.title("Monster Encounter")

        # aligning row/column growth based on size.
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=5)
        self.grid_columnconfigure(1, weight=1)
        self.__encounter = Encounter()

        self.__main: tk.Frame = MenuPanel(self)
        self.load_order_panel()
        self.__sidebar: tk.Frame = OrderPanel(self, self.__encounter)
        self.__sidebar.grid(row=0, column=1, padx=1, pady=2,
                            sticky="NSEW")

    def load_order_panel(self) -> None:
        """Loads the panel."""
        self.load_panel(MenuPanel(self))

    def load_panel(self, panel: tk.Frame) -> None:
        """Loads the main panel."""
        if self.__main is not None:
            self.__main.destroy()
        self.__main = panel
        self.__main.grid(row=0, column=0, padx=2, pady=10,
                         sticky="NSEW")

    def save_monster(self, monster: Monster) -> None:
        """Save a monster to the order panel."""
        self.__sidebar.save_monster(monster)

    def new_encounter(self) -> None:
        """Clears away encounter."""
        self.__encounter = Encounter()
        return self.__encounter
