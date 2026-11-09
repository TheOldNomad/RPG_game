from __future__ import annotations

from pathlib import Path
from typing import TYPE_CHECKING

import yaml

from game_files.player_subsystems_and_data.player_skill_system.skills.skill import Skill

if TYPE_CHECKING:
    from game_files.entities.player import Player

SKILLS_DIR = Path(__file__).parents[2] / "class_skill_modules"


class SkillTreeTemplate:
    def __init__(self, skill_module_name: str) -> None:
        self.skill_tree = self._load_skills(SKILLS_DIR / f"{skill_module_name}.yaml")

    @staticmethod
    def _load_skills(file_path: Path) -> list[Skill]:
        print(file_path, file_path.exists())
        with Path.open(file_path, encoding="utf-8") as file:
            raw_skills = yaml.safe_load(file)
        return [Skill(**skill_data) for skill_data in raw_skills]

    def view_character_skill_tree(self) -> None:
        print(f"{self.skill_tree}")

    def choose_skill(self, skill_index: int) -> Skill:
        return self.skill_tree[skill_index]

    def acquire_skill(self, player: Player, skill_index: int) -> None:
        player.acquired_skills.append(self.skill_tree[skill_index])
