from __future__ import annotations

from pathlib import Path
from typing import TYPE_CHECKING

import yaml

from game_files.entities.damage_dealing_entity import DamageDealingEntity
from game_files.inventories.player_inventory import Inventory
from game_files.inventories.weapon_and_armor_slots import WeaponAndArmorSlots
from game_files.player_subsystems_and_data.player_character_sheet.player_base_attributes import (
    PlayerAbilities,
    PlayerBaseAttributes,
)

if TYPE_CHECKING:
    from game_files.menus import player_stat_change_menu, skill_tree_menu
    from game_files.player_subsystems_and_data.player_skill_system.character_perks.perk import Perk
    from game_files.player_subsystems_and_data.player_skill_system.skills.skill import Skill


class Player(DamageDealingEntity):
    rpg_class: str
    current_level: int
    experience_points: int
    acquired_skills: list[Skill]
    acquired_perk: Perk | None

    def __init__(self, given_name: str, given_rpg_class: str, skill_module_name: str):
        from game_files.player_subsystems_and_data.player_skill_system.skills.skill_tree_template import (
            SkillTreeTemplate,
        )

        self.name = given_name
        self.rpg_class = given_rpg_class
        self.current_level = 1
        self.experience_points = 0
        self.health_points = 0
        self.damage_points = 0
        self.stat_change_points = 0
        self.alive = True
        self.damage_stockphrases = ["Motherfucker", "Uuu suka", "You wanker", "Fuck, I'm bleeding"]
        self.death_stockphrases = ["Uuu suka", "I'm seeing stars...", "Bratan, this is fiasco", "I will meet Reagan.."]
        self.acquired_skills = []
        self.chosen_perk: Perk | None = None
        self.weapon_and_armor_slots = WeaponAndArmorSlots()
        self.inventory = Inventory()
        self.attributes = PlayerBaseAttributes()
        self.abilities = PlayerAbilities()
        self.skill_tree = SkillTreeTemplate(skill_module_name)

    def see_player_state(self) -> None:
        print(
            f"{self.name}\n {self.rpg_class}\n Level {self.current_level}\n Experience {self.experience_points}/1000\n \
              Health points {self.health_points}"
        )

    def gain_experience_points(self, gained_xp: int) -> None:
        self.experience_points += gained_xp
        if self.experience_points >= 1000:
            self.experience_points -= 1000
            self.level_up()

    def change_stats(self) -> None:
        self.stat_change_points += 3
        player_stat_change_menu.change_player_stats(self.abilities, self.stat_change_points)

    def level_up(self) -> None:
        self.current_level += 1
        self.minimal_damage += 5
        self.maximal_damage += 5
        if self.current_level / 2:
            skill_tree_menu.pick_new_skill(self)
        if self.current_level / 4:
            self.change_stats()
