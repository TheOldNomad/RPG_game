import random

from game_files.entities.player import Player
from game_files.player_subsystems_and_data.player_skill_system.skills.warrior_skills.warrior_skill_tree import (
    WarriorSkillTree,
)


class WarriorPlayer(Player):
    def __init__(self, given_name: str) -> None:
        super().__init__(given_name, "Warrior", skill_module_name="warrior_skill_module")
        self.health_points = 60
        self.minimal_damage = 45
        self.maximal_damage = 90
        self.strength = 7
        self.magic = 3
        self.endurance = 6
        self.intelligence = 4
        self.perception = 5
        self.dexterity = 5
        self.general_damage = random.randint(self.minimal_damage, self.maximal_damage)
        self.skill_tree = WarriorSkillTree()
