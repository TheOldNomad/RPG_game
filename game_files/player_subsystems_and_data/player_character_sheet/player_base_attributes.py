from dataclasses import dataclass, field, fields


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
    strength: int = field(
        default=1,
        metadata={
            "description": "affects two-handed and one-handed weapons, brawl and intimidation",
            "min": 1,
            "max": 20,
        },
    )
    magic: int = field(default=1, metadata={"description": "affects long-range weapons, healing; "})
    endurance: int = field(default=1, metadata={"description": "affects "})
    intelligence: int = field(default=1, metadata={"description": "affects healing, analysis, "})
    perception: int = field(default=1, metadata={"description": "affects long-range weapons, "})
    dexterity: int = field(default=1, metadata={"description": "affects: bombs, dodge, stealth and lockpicking"})


@dataclass
class PlayerAbilities(CharacterSheet):
    one_handed_weapons: int = field(default=1, metadata={"description": "affects ", "min": 1, "max": 100})
    two_handed_weapons: int = field(default=1, metadata={"description": "affects", "min": 1, "max": 100})
    long_range_weapons: int = field(default=1, metadata={"description": "affects ", "min": 1, "max": 100})
    bombs: int = field(default=1, metadata={"description": "affects", "min": 1, "max": 100})

    brawl: int = field(default=1, metadata={"description": "affects ", "min": 1, "max": 100})
    dodge: int = field(default=1, metadata={"description": "affects ", "min": 1, "max": 100})
    stealth: int = field(default=1, metadata={"description": "affects ", "min": 1, "max": 100})
    healing: int = field(default=1, metadata={"description": "affects ", "min": 1, "max": 100})
    concentration: int = field(default=1, metadata={"description": "affects ", "min": 1, "max": 100})
    analysis: int = field(default=1, metadata={"description": "affects ", "min": 1, "max": 100})
    lockpicking: int = field(default=1, metadata={"description": "affects ", "min": 1, "max": 100})
    crafring: int = field(default=1, metadata={"description": "affects ", "min": 1, "max": 100})

    charisma: int = field(default=1, metadata={"description": "affects ", "min": 1, "max": 100})
    intimidation: int = field(default=1, metadata={"description": "affects ", "min": 1, "max": 100})
    manipulation: int = field(default=1, metadata={"description": "affects ", "min": 1, "max": 100})
    barter: int = field(default=1, metadata={"description": "affects ", "min": 1, "max": 100})
