from game_files.entities.player import Player
from game_files.player_subsystems_and_data.player_skill_system.character_perks.perk import Perk
from game_files.player_subsystems_and_data.player_skill_system.character_perks.perk_list import PerkList


def view_all_perks(perk_list: PerkList) -> None:
    perk_list.view_perk_list()


def select_perk(perk_list: PerkList, perk_index: int) -> None:
    perk_list.choose_perk(perk_index)


def see_perk_description(perk_list: PerkList, perk_to_acquire: Perk) -> None:
    perk_list.see_perk_description(perk_to_acquire)


def acquire_selected_perk(perk_list: PerkList, perk_to_acquire: Perk, player_character: Player) -> None:
    perk_list.acquire_perk(player_character, perk_to_acquire)
