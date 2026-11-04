from dataclasses import dataclass, fields


@dataclass
class CharacterSheet:
    def see_player_attributes(self) -> None:
        for player_parameter in fields(self):
            parameter_value = getattr(self, player_parameter.name)
            print(f"{player_parameter.name}: {parameter_value}")

    def change_attributes(self, points_to_add: int, stat_to_change: str) -> None:
        for player_parameter in fields(self):
            parameter_value = getattr(self, player_parameter.name)
            if player_parameter.name == stat_to_change:
                player_parameter = setattr(self, player_parameter.name, parameter_value + points_to_add)
                return
            raise ValueError


@dataclass
class PlayerBaseAttributes(CharacterSheet):
    strength: int = 0
    magic: int = 0
    endurance: int = 0
    intelligence: int = 0
    perception: int = 0
    dexterity: int = 0


@dataclass
class PlayerAbilities(CharacterSheet):
    one_handed_weapons: int = 0
    two_handed_weapons: int = 0
    long_range_weapons: int = 0
    bombs: int = 0

    brawl: int = 0
    dodge: int = 0
    stealth: int = 0
    healing: int = 0
    concentration: int = 0
    analysis: int = 0
    lockpicking: int = 0
    crafring: int = 0

    charisma: int = 0
    intimidation: int = 0
    manipulation: int = 0
    barter: int = 0
