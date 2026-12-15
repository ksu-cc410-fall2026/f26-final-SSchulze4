"""Order Panel.

Contains a tree of all monsters in the encounter,
the encounter number, edit, delete, and new encounter buttons.

Author: Sean Schulze
Version: 0.1
"""
import tkinter as tk
from tkinter import Frame, Button
from tkinter.ttk import Treeview, Scrollbar
from typing import List
from MonsterEncounter.monsterencounter.data.monsters.Monster import Monster
from MonsterEncounter.monsterencounter.gui.MonsterPanel import MonsterPanel


class OrderPanel(tk.Frame):
    """Order Panel."""

    def __init__(self, master: tk.Tk, encounter) -> None:
        """Init method."""
        self.__master = master
        self.__encounter = encounter
        self.__monsters: List[Monster] = []
        tk.Frame.__init__(self, master=self.__master)
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)

        encounter_label = tk.Label(master=self, text="Encounter:")
        encounter_label.grid(row=0, column=0, columnspan=2, padx=2, pady=2, sticky="NSEW")

        # Treeview monster list
        list_frame: Frame = Frame(master=self)
        list_frame.grid_columnconfigure(0, weight=1)
        list_frame.grid_rowconfigure(0, weight=1)
        self.__monster_list = Treeview(master=list_frame, show="tree",
                                       selectmode="browse")
        monster_list_scrollbar = Scrollbar(master=list_frame, orient="vertical",
                                           command=self.__monster_list.yview)
        self.__monster_list.configure(yscrollcommand=monster_list_scrollbar.set)
        self.__monster_list.grid(row=0, column=0, sticky="NSEW")
        monster_list_scrollbar.grid(row=0, column=1, sticky="NSE")
        list_frame.grid(row=1, column=0, columnspan=2, sticky="NSEW")

        # Edit button
        button = tk.Button(master=self, text="Edit",
                           command=lambda x="edit":
                           self.action_performed(x))
        button.grid(row=2, column=0, sticky="NSEW")

        # Delete button
        delete_button = Button(master=self, text="Delete",
                               command=lambda:
                               self.action_performed("delete"))
        delete_button.grid(row=2, column=1, sticky="NSEW")

        # Total CR
        total_cr_label = tk.Label(master=self, text="Total CR:")
        total_cr_label.grid(row=3, column=0, padx=2, pady=2, sticky="NSEW")

        self.__total_cr_num = tk.Label(
            master=self, text=str(self.__encounter.totalcr))
        self.__total_cr_num.grid(row=3, column=1, padx=2, pady=2, sticky="NSEW")

        # New Encounter button
        button = tk.Button(master=self, text="New Encounter",
                           command=lambda x="new encounter":
                           self.action_performed(x))
        button.grid(row=4, column=0, columnspan=2, sticky="NSEW")

        # Load existing monsters
        for monster in self.__encounter:
            self.save_monster(monster)

    def action_performed(self, text: str) -> None:
        """Performs given text action."""
        print(text)

        if text == "edit":
            node = self.__monster_list.focus()
            if node:
                index = self.__monster_list.index(node)
                monster: Monster = self.__monsters[index]
                panel = MonsterPanel(self.__master, monster)
                self.__master.load_panel(panel)

        elif text == "delete":
            node = self.__monster_list.focus()
            if node:
                index = self.__monster_list.index(node)
                monster = self.__monsters.pop(index)
                self.__encounter.remove_monster(monster)
                self.__monster_list.delete(node)
                self.__update_encounter()

        elif text == "new encounter":
            self.__encounter = self.__master.new_encounter()
            self.__monsters.clear()

            for node in self.__monster_list.get_children():
                self.__monster_list.delete(node)

            self.__update_encounter()

    def save_monster(self, monster: Monster) -> None:
        """Saves monster in tree."""
        if monster in self.__monsters:
            index = self.__monsters.index(monster)
            node = self.__monster_list.get_children()[index]
            self.__monster_list.item(node, text=str(monster))
        else:
            self.__monsters.append(monster)
            self.__monster_list.insert(
                parent="", index="end", text=str(monster))
            self.__encounter.add_monster(monster)

        self.__update_encounter()

    def __update_encounter(self) -> None:
        """Update encounter."""
        self.__total_cr_num.config(
            text=str(self.__encounter.totalcr))
