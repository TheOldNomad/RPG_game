from pathlib import Path

import yaml

from game_files.entities.player import Player
from game_files.player_subsystems_and_data.player_skill_system.character_perks.perk import Perk

PERKS_DIR = Path(__file__).parents[0]


class PerkList:
    def __init__(self) -> None:
        self.perk_list = self._import_perks(PERKS_DIR / "perk_module.yaml")

    @staticmethod
    def _import_perks(perk_module_path: Path) -> list[Perk]:
        with Path.open(perk_module_path, encoding="utf-8") as file:
            raw_perks = yaml.safe_load(file)
        return [Perk(**perk_data) for perk_data in raw_perks]

    def view_perk_list(self) -> None:
        print(f"{self.perk_list}")

    def choose_perk(self, perk_index: int) -> Perk:
        return self.perk_list[perk_index]

    def see_perk_description(self, perk_to_acquire: Perk) -> None:
        perk_to_acquire.view_perk_description()

    def acquire_perk(self, player: Player, perk_to_acquire: Perk) -> None:
        player.chosen_perk = perk_to_acquire
