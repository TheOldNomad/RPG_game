import random

from game_files.entities.player import Player
from game_files.player_subsystems_and_data.player_skill_system.skills.thief_skills.thief_skill_tree import (
    ThiefSkillTree,
)


class ThiefPlayer(Player):
    def __init__(self, given_name: str) -> None:
        super().__init__(given_name, "Thief", skill_module_name="thief_skill_module")
        self.health_points = 50
        self.minimal_damage = 35
        self.maximal_damage = 75
        self.general_damage = random.randint(self.minimal_damage, self.maximal_damage)
        self.strength = 4
        self.magic = 4
        self.endurance = 7
        self.intelligence = 6
        self.perception = 8
        self.dexterity = 7
        self.skill_tree = ThiefSkillTree()
