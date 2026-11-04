from __future__ import annotations

from typing import TYPE_CHECKING

from game_files.player_subsystems_and_data.player_skill_system.character_perks import perk_menu_and_list_mediator
from game_files.player_subsystems_and_data.player_skill_system.character_perks.perk import Perk

if TYPE_CHECKING:
    from game_files.entities.player import Player
    from game_files.player_subsystems_and_data.player_skill_system.character_perks.perk_list import PerkList


def acquire_perk(player_character: Player, perk_list: PerkList) -> None:
    perk_menu_and_list_mediator.view_all_perks(perk_list)
    perk_index = int(input("Please, choose a perk"))
    current_perk = perk_menu_and_list_mediator.select_perk(perk_list, perk_index)
    user_input = input(f"""You have selected a {current_perk} What do you want to do next?
        1 - acquire the perk
        2 - see the perk's description
        3 - return
        """)
    match user_input:
        case "_":
            print("No such option, try again")
            return
        case "1":
            if not isinstance(current_perk, Perk):
                print("Cannot use this item, try again, chief")
                return
            perk_menu_and_list_mediator.acquire_selected_perk(perk_list, current_perk, player_character)
        case "2":
            if not isinstance(current_perk, Perk):
                print("Cannot use this item, try again, chief")
                return
            perk_menu_and_list_mediator.see_perk_description(perk_list, current_perk)
        case "3":
            return
