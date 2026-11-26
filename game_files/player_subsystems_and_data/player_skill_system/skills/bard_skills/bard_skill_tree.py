from game_files.player_subsystems_and_data.player_skill_system.skills.skill_tree_template import SkillTreeTemplate


class BardSkillTree(SkillTreeTemplate):
    def __init__(self) -> None:
        super().__init__(skill_module_name="bard_skill_module")
