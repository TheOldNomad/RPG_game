from game_files.entities.player import Player
from game_files.player_subsystems_and_data.player_skill_system.character_perks.perk import Perk


class PerkList:
    def __init__(self) -> None:
        self.perk_list = []

    def view_perk_list(self) -> None:
        print(f"{self.perk_list}")

    def choose_perk(self, perk_index: int) -> Perk:
        return self.perk_list[perk_index]

    def see_perk_description(self, perk_to_acquire: Perk) -> None:
        perk_to_acquire.view_perk_description()

    def acquire_perk(self, player: Player, perk_to_acquire: Perk) -> None:
        player.chosen_perk = perk_to_acquire
