from game_files.player_subsystems_and_data.player_character_sheet.player_base_attributes import CharacterSheet


def change_player_stats(player_stats: CharacterSheet, stat_change_points: int) -> None:
    player_stats.see_player_attributes()
    user_input = input("""These are your character's attributes. Would you like to change them?
    1 - yes
    2 - no""")
    while True:
        match user_input:
            case "2":
                return
            case "1":
                stat_to_change = input("Which attribute would you like to change? Choose one ability at a time")
                points_to_add = int(
                    input(
                        f"How much points would you like to add? The number of available points is {stat_change_points}"
                    )
                )
                points_to_add = stat_change_points - points_to_add
                if points_to_add < 0:
                    print()
                    points_to_add = 0
                    continue
                player_stats.change_attributes(points_to_add, stat_to_change)
            case _:
                print("No such option exists, try again")
                continue
