"""Type Panel.

Shows the list of monsters for the given type.
When you click on a given monster it should take
you to that monsters specific panel. The list of
options are generated automatically.

Author: Sean Schulze
Version: 0.1
"""
import tkinter as tk
from typing import List
from MonsterEncounter.monsterencounter.data.monsters.MonsterSearch import MonsterSearch
from MonsterEncounter.monsterencounter.data.monsters.Monster import Monster
# Panels
from MonsterEncounter.monsterencounter.gui.MonsterPanel import MonsterPanel


class TypePanel(tk.Frame):
    """Monster type panel.

    Lists every monster of that type.
    """

    def __init__(self, master: tk.Tk, monsters: List[Monster]) -> None:
        """Init."""
        self.__master = master
        self._monsters: List[Monster] = monsters
        tk.Frame.__init__(self, master=self.__master)

        # https://howtoknowhub.com/how-to-tkinter-how-to-how-a-scroll-on-a-window/#step-by-step-instructions
        # https://stackoverflow.com/questions/1844995/how-to-add-a-scrollbar-to-a-window-with-tkinter
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)
        self._canvas = tk.Canvas(master=self)
        self._canvas.grid(row=0, column=0, sticky="NSEW")
        self._scrollbar = tk.Scrollbar(master=self, orient="vertical",
                                       command=self._canvas.yview)
        self._scrollbar.grid(row=0, column=1, sticky="NS")
        self._canvas.configure(yscrollcommand=self._scrollbar.set)
        self._frame = tk.Frame(master=self._canvas)
        self._canvas.create_window((0, 0), window=self._frame, anchor="nw", tags="content")
        self._frame.bind("<Configure>", lambda event: self._canvas.configure(scrollregion=self._canvas.bbox("all")))
        self._canvas.bind("<Configure>", lambda event: self._canvas.itemconfigure("content", width=event.width))
        self._frame.grid_columnconfigure(0, weight=1)

        self._search = tk.StringVar()
        search_entry = tk.Entry(master=self._frame, textvariable=self._search)
        search_entry.grid(row=0, column=0, padx=2, pady=2, sticky="NSEW")
        search_button = tk.Button(master=self._frame, text="Search Name or CR:",
                                  command=self.search_monsters)
        search_button.grid(row=0, column=1, padx=2, pady=2)
        i = 1
        for monster in self._monsters:
            self._frame.grid_rowconfigure(i, weight=1)
            button = tk.Button(master=self._frame, text=monster.name,
                               command=lambda x=monster:
                               self.action_performed(x))
            button.grid(row=i, column=0, padx=2, pady=2,
                        sticky="NSEW")
            i += 1

    # had to get rid of Optional[Monster], caused problems
    def action_performed(self, monster) -> None:
        """Loads given panel based on actual monster."""
        if isinstance(monster, list):
            panel1: TypePanel = TypePanel(self.__master, monster)
            self.__master.load_panel(panel1)
        else:
            panel2: MonsterPanel = MonsterPanel(self.__master, monster)
            self.__master.load_panel(panel2)

    def search_monsters(self) -> None:
        """Search for name by name/cr."""
        search: MonsterSearch = MonsterSearch()
        monsters: List[Monster] = []
        name: str = self._search.get().strip()
        if name.isdigit():
            monsters = search.find_monster_cr(self._search.get())
            self.action_performed(monsters)
        else:
            monsters = search.find_monster_name(self._search.get())
            self.action_performed(monsters)
