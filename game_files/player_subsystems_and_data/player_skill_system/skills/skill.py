from dataclasses import dataclass


@dataclass
class Skill:
    required_level: int
    description: str
    name: str

    def view_skill_description(self) -> str:
        return self.description


class StatChangeSkill(Skill):
    def __init__(self, name: str, description: str, stat_change_amount: int, required_level: int) -> None:
        self.name = name
        self.description = description
        self.stat_change_amount = stat_change_amount
        self.required_level = required_level


class AbilityChangeSkill(Skill):
    def __init__(self, name: str, description: str, effect: int, required_level: int) -> None:
        self.name = name
        self.description = description
        self.effect = effect
        self.required_level = required_level
