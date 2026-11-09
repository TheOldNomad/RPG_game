from __future__ import annotations

from typing import TYPE_CHECKING

from game_files.player_subsystems_and_data.player_skill_system.character_perks.perk import Perk

if TYPE_CHECKING:
    from game_files.entities.player import Player
    from game_files.player_subsystems_and_data.player_skill_system.character_perks.perk_list import PerkList


def acquire_perk(player_character: Player, perk_list: PerkList) -> None:
    perk_list.view_perk_list()
    perk_index = int(input("Please, choose a perk"))
    current_perk = perk_list.choose_perk(perk_index)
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
            perk_list.acquire_perk(player_character, current_perk)
        case "2":
            if not isinstance(current_perk, Perk):
                print("Cannot use this item, try again, chief")
                return
            perk_list.see_perk_description(current_perk)
        case "3":
            return
