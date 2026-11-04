class Skill:
    required_level: int
    description: str
    name: str

    def view_skill_description(self) -> str:
        return self.description


class StatChangeSkill(Skill):
    def __init__(self, name: str, description: str, effect: int) -> None:
        self.name = name
        self.description = description
        self.effect = effect


class AbilityChangeSkill(Skill):
    def __init__(self, name: str, description: str, effect: int) -> None:
        self.name = name
        self.description = description
        self.effect = effect
