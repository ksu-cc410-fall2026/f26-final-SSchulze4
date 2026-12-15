"""Monster Panel.

Shows the given monster and its stats.

Author: Sean Schule
Version: 0.1
"""
import tkinter as tk
import random
from tkinter import Button
from typing import Optional
from tkinter.ttk import Combobox
from MonsterEncounter.monsterencounter.data.monsters.Monster import Monster
from MonsterEncounter.monsterencounter.data.enum.Difficulty import Difficulty


class MonsterPanel(tk.Frame):
    """Constructs Monster panel."""

    def __init__(self, master, monster: Optional[Monster] = None, buttons: bool = True) -> None:
        """Initialize."""
        self._master = master
        self._buttons = buttons
        if monster is None:
            self._monster: Monster = Monster()
        else:
            self._monster = monster

        super().__init__(master=master)

        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)
        self.grid_columnconfigure(2, weight=1)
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

        for i in range(30):
            self._frame.grid_rowconfigure(i, weight=1)

        # Name
        name = tk.Label(master=self._frame, text=self._monster.name)
        name.grid(row=0, column=0, columnspan=2, padx=2, pady=2, sticky="SEW")

        # Meta
        meta = tk.Label(master=self._frame, text=self._monster.meta)
        meta.grid(row=1, column=0, columnspan=2, padx=2, pady=2, sticky="SEW")

        # Challenge
        challenge = tk.Label(master=self._frame, text=f"Challenge Rating: {self._monster.challenge}")
        challenge.grid(row=2, column=0, columnspan=2, padx=2, pady=2, sticky="SEW")

        # Adjusted CR
        cr = tk.Label(master=self._frame, text=f"Adjusted CR: {self._monster.cr}")
        cr.grid(row=3, column=0, columnspan=2, padx=2, pady=2, sticky="SEW")

        # Difficulty
        difficulty = tk.Label(master=self._frame, text="Difficulty:")
        difficulty.grid(row=4, column=0, padx=10, pady=2, sticky="E")

        self._difficulty: tk.StringVar = tk.StringVar(value=str(self._monster.difficulty))

        difficulty_combo: Combobox = Combobox(master=self._frame, textvariable=self._difficulty)
        difficulty_combo["values"] = [str(x) for x in Difficulty]
        difficulty_combo.grid(row=4, column=1, padx=10, pady=2, sticky="W")

        # Core Stats
        title = tk.Label(master=self._frame, text="Core Stats")
        title.grid(row=5, column=0, columnspan=2, padx=2, pady=5)

        # Strength
        strength = tk.Label(master=self._frame, text="Strength: " + str(self._monster.strength))
        strength.grid(row=6, column=0, padx=2, pady=2, sticky="E")

        strength_mod = tk.Label(master=self._frame, text=f"Strength Mod: {self._monster.strength_mod():+}")
        strength_mod.grid(row=6, column=1, padx=2, pady=2, sticky="W")

        # Dexterity
        dexterity = tk.Label(master=self._frame, text="Dexterity: " + str(self._monster.dexterity))
        dexterity.grid(row=7, column=0, padx=2, pady=2, sticky="E")

        dexterity_mod = tk.Label(master=self._frame, text=f"Dexterity Mod: {self._monster.dexterity_mod():+}")
        dexterity_mod.grid(row=7, column=1, padx=2, pady=2, sticky="W")

        # Constitution
        constitution = tk.Label(master=self._frame, text="Constitution: " + str(self._monster.constitution))
        constitution.grid(row=8, column=0, padx=2, pady=2, sticky="E")

        constitution_mod = tk.Label(master=self._frame, text=f"Constitution Mod: {self._monster.constitution_mod():+}")
        constitution_mod.grid(row=8, column=1, padx=2, pady=2, sticky="W")

        # Intelligence
        intelligence = tk.Label(master=self._frame, text="Intelligence: " + str(self._monster.intelligence))
        intelligence.grid(row=9, column=0, padx=2, pady=2, sticky="E")

        intelligence_mod = tk.Label(master=self._frame, text=f"Intelligence Mod: {self._monster.intelligence_mod():+}")
        intelligence_mod.grid(row=9, column=1, padx=2, pady=2, sticky="W")

        # Wisdom
        wisdom = tk.Label(master=self._frame, text="Wisdom: " + str(self._monster.wisdom))
        wisdom.grid(row=10, column=0, padx=2, pady=2, sticky="E")

        wisdom_mod = tk.Label(master=self._frame, text=f"Wisdom Mod: {self._monster.wisdom_mod():+}")
        wisdom_mod.grid(row=10, column=1, padx=2, pady=2, sticky="W")

        # Charisma
        charisma = tk.Label(master=self._frame, text="Charisma: " + str(self._monster.charisma))
        charisma.grid(row=11, column=0, padx=2, pady=2, sticky="E")

        charisma_mod = tk.Label(master=self._frame, text=f"Charisma Mod: {self._monster.charisma_mod():+}")
        charisma_mod.grid(row=11, column=1, padx=2, pady=2, sticky="W")

        # Combat Stats
        title = tk.Label(master=self._frame, text="Combat Stats:")
        title.grid(row=12, column=0, columnspan=2, padx=2, pady=5)

        # Armor Class
        armor = tk.Label(master=self._frame, text="Armor Class: " + str(self._monster.armor_class))
        armor.grid(row=13, column=0, columnspan=2, padx=2, pady=2)

        # Hit Points
        # https://realpython.com/python-gui-tkinter/#getting-user-input-with-entry-widgets
        title = tk.Label(master=self._frame, text="Hit Points: ")
        title.grid(row=14, column=0, padx=0, pady=2, sticky="E")
        self._current_hp = tk.StringVar(value=str(self._monster.current_hit_points))
        chp_entry = tk.Entry(master=self._frame, textvariable=self._current_hp, width=5)
        chp_entry.grid(row=14, column=1, padx=0, pady=2, sticky="W")
        title = tk.Label(master=self._frame, text="/" + str(self._monster.total_hit_points))
        title.grid(row=14, column=0, columnspan=2, padx=0, pady=2, sticky="E")

        # Speed
        speed = tk.Label(master=self._frame, text="Speed: " + str(self._monster.speed))
        speed.grid(row=15, column=0, columnspan=2, padx=2, pady=2)

        # Saving Throws
        saving = tk.Label(master=self._frame, text="Saving Throws: " + str(self._monster.saving_throws))
        saving.grid(row=16, column=0, columnspan=2, padx=2, pady=5)

        # Skills
        skills = tk.Label(master=self._frame, text=f"Skills: {self._monster.skills}")
        skills.grid(row=17, column=0, columnspan=2, padx=2, pady=2)

        # Senses
        senses = tk.Label(master=self._frame, text=f"Senses: {self._monster.senses}")
        senses.grid(row=18, column=0, columnspan=2, padx=2, pady=2)

        # Languages
        language = tk.Label(master=self._frame, text=f"Languages: {self._monster.languages}")
        language.grid(row=19, column=0, columnspan=2, padx=2, pady=2)

        # Damage Vulnerabilities
        if self._monster.damage_vulnerabilities is not None:
            vuln = tk.Label(master=self._frame, text="Damage Vulnerabilities: " + str(self._monster.damage_vulnerabilities),
                            wraplength=500, justify="left", anchor="w")
            vuln.grid(row=20, column=0, columnspan=2, padx=2, pady=2)

        # Damage Resistances
        if self._monster.damage_resistances is not None:
            resist = tk.Label(master=self._frame, text="Damage Resistances: " + str(self._monster.damage_resistances),
                              wraplength=500, justify="left", anchor="w")
            resist.grid(row=21, column=0, columnspan=2, padx=2, pady=2)

        # Damage Immunities
        if self._monster.damage_immunities is not None:
            dam_immune = tk.Label(master=self._frame, text="Damage Immunities: " + str(self._monster.damage_immunities),
                                  wraplength=500, justify="left", anchor="w")
            dam_immune.grid(row=22, column=0, columnspan=2, padx=2, pady=2)

        # Condition Immunities
        if self._monster.condition_immunities is not None:
            cond_immune = tk.Label(master=self._frame, text="Condition Immunities: " + str(self._monster.condition_immunities),
                                   wraplength=500, justify="left", anchor="w")
            cond_immune.grid(row=23, column=0, columnspan=2, padx=2, pady=2)

        # https://pythonguides.com/tkinter-label-wrap-text/
        # Traits
        if self._monster.traits is not None:
            traits: tk.Label = tk.Label(master=self._frame, text="Traits: " + str(self._monster.traits),
                                        wraplength=500, justify="left", anchor="w")
            traits.grid(row=25, column=0, columnspan=4, padx=10, pady=2, sticky="NSEW")
        # Actions
        if self._monster.actions is not None:
            actions: tk.Label = tk.Label(master=self._frame, text="Actions: " + str(self._monster.actions),
                                         wraplength=500, justify="left", anchor="w")
            actions.grid(row=26, column=0, columnspan=4, padx=10, pady=2, sticky="NSEW")
        # Legendary Actions
        if self._monster.legendary_actions is not None:
            legend: tk.Label = tk.Label(master=self._frame, text="Legendary Actions: " + str(self._monster.legendary_actions),
                                        wraplength=500, justify="left", anchor="w")
            legend.grid(row=27, column=0, columnspan=4, padx=10, pady=2, sticky="NSEW")

        if self._buttons:
            # save button
            save: tk.Button = tk.Button(master=self._frame, text="Save",
                                        command=lambda:
                                        self.action_performed("save"))
            save.grid(row=29, column=0, padx=2, pady=2, sticky="S")
            # cancel
            cancel = Button(master=self._frame, text="Cancel",
                            command=lambda:
                            self.action_performed("cancel"))
            cancel.grid(row=29, column=1, sticky="S")
            # Dice rolling
            self._dice_result = tk.Label(master=self._frame, text="Rolled: ")
            self._dice_result.grid(row=6, column=2, padx=2, pady=2, sticky="NSEW")
            num: int = 7
            for sides in [20, 12, 10, 8, 6, 4]:
                button = tk.Button(master=self._frame, text=f"D{sides}",
                                   command=lambda x=sides: self.rolling_dice(x))
                button.grid(row=num, column=2, padx=2, pady=2, sticky="NSEW")
                num += 1

    def action_performed(self, text: str) -> None:
        """Handle button actions."""
        print(text)
        if text == "save":
            self._monster.difficulty = Difficulty(self._difficulty.get())
            if self._current_hp.get().isdigit():
                if int(self._current_hp.get()) <= self._monster.total_hit_points:
                    self._monster.current_hit_points = int(self._current_hp.get())
            self._master.save_monster(self._monster)
            if self._buttons:
                self._master.load_order_panel()
        elif text == "cancel":
            if self._buttons:
                self._master.load_order_panel()

    def rolling_dice(self, sides: int) -> None:
        """Receives d type to roll random int."""
        result: str = str(random.randint(1, sides))
        self._dice_result.config(text=f"D{sides}: " + result)
