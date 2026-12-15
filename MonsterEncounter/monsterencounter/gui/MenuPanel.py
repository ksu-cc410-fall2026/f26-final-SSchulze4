"""Menu Panel.

Class to represent the main ordering screen panel.
It should contain 12 panel buttons.
Each button will be based on one of 14 monster types.
When clicked, those buttons should call a method to load
the appropriate panel into the main panel that will then list
all monsters of that type.

Author: Sean Schulze
Version: 0.1
"""
import tkinter as tk
from typing import List
from MonsterEncounter.monsterencounter.data.monsters.Menu import Menu
from MonsterEncounter.monsterencounter.data.monsters.Monster import Monster
# Panel
from MonsterEncounter.monsterencounter.gui.TypePanel import TypePanel


class MenuPanel(tk.Frame):
    """Menu panel.

    Main window for selecting monster type.
    """

    def __init__(self, master: tk.Tk) -> None:
        """Init."""
        self.__master = master
        tk.Frame.__init__(self, master=self.__master)
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)

        # Aberrations
        button = tk.Button(master=self, text="Aberrations",
                           command=lambda x=Menu.aberration():
                           self.action_performed(x))
        button.grid(row=0, column=0, padx=2, pady=2, sticky="NSEW")

        # Beasts
        button = tk.Button(master=self, text="Beasts",
                           command=lambda x=Menu.beast():
                           self.action_performed(x))
        button.grid(row=0, column=1, padx=2, pady=2, sticky="NSEW")

        # Celestial
        button = tk.Button(master=self, text="Celestial",
                           command=lambda x=Menu.celestial():
                           self.action_performed(x))
        button.grid(row=1, column=0, padx=2, pady=2, sticky="NSEW")

        # Construct
        button = tk.Button(master=self, text="Construct",
                           command=lambda x=Menu.construct():
                           self.action_performed(x))
        button.grid(row=1, column=1, padx=2, pady=2, sticky="NSEW")

        # Dragon
        button = tk.Button(master=self, text="Dragon",
                           command=lambda x=Menu.dragon():
                           self.action_performed(x))
        button.grid(row=2, column=0, padx=2, pady=2, sticky="NSEW")

        # Elemental
        button = tk.Button(master=self, text="Elemental",
                           command=lambda x=Menu.elemental():
                           self.action_performed(x))
        button.grid(row=2, column=1, padx=2, pady=2, sticky="NSEW")

        # Fey
        button = tk.Button(master=self, text="Fey",
                           command=lambda x=Menu.fey():
                           self.action_performed(x))
        button.grid(row=3, column=0, padx=2, pady=2, sticky="NSEW")

        # Fiend
        button = tk.Button(master=self, text="Fiend",
                           command=lambda x=Menu.fiend():
                           self.action_performed(x))
        button.grid(row=3, column=1, padx=2, pady=2, sticky="NSEW")

        # Giant
        button = tk.Button(master=self, text="Giant",
                           command=lambda x=Menu.giant():
                           self.action_performed(x))
        button.grid(row=4, column=0, padx=2, pady=2, sticky="NSEW")

        # Humanoid
        button = tk.Button(master=self, text="Humanoid",
                           command=lambda x=Menu.humanoid():
                           self.action_performed(x))
        button.grid(row=4, column=1, padx=2, pady=2, sticky="NSEW")

        # Monstrosity
        button = tk.Button(master=self, text="Monstrosity",
                           command=lambda x=Menu.monstrosity():
                           self.action_performed(x))
        button.grid(row=5, column=0, padx=2, pady=2, sticky="NSEW")

        # Ooze
        button = tk.Button(master=self, text="Ooze",
                           command=lambda x=Menu.ooze():
                           self.action_performed(x))
        button.grid(row=5, column=1, padx=2, pady=2, sticky="NSEW")

        # Plant
        button = tk.Button(master=self, text="Plant",
                           command=lambda x=Menu.plant():
                           self.action_performed(x))
        button.grid(row=6, column=0, padx=2, pady=2, sticky="NSEW")

        # Undead
        button = tk.Button(master=self, text="Undead",
                           command=lambda x=Menu.undead():
                           self.action_performed(x))
        button.grid(row=6, column=1, padx=2, pady=2, sticky="NSEW")

        # Full
        button = tk.Button(master=self, text="All Monsters",
                           command=lambda x=Menu.full():
                           self.action_performed(x))
        button.grid(row=7, column=0, padx=2, pady=2, sticky="NSEW")

        # Empty list/search
        button = tk.Button(master=self, text="Search",
                           command=lambda x=[]:
                           self.action_performed(x))
        button.grid(row=7, column=1, padx=2, pady=2, sticky="NSEW")

    def action_performed(self, monsters: List[Monster]) -> None:
        """Loads given panel based on actual List."""
        panel = TypePanel(self.__master, monsters)
        self.__master.load_panel(panel)
