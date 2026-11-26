from game_files.player_subsystems_and_data.player_skill_system.skills.skill_tree_template import SkillTreeTemplate


class ThiefSkillTree(SkillTreeTemplate):
    def __init__(self) -> None:
        super().__init__(skill_module_name="thief_skill_module")
