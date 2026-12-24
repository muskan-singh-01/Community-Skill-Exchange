
from models.skill import Skill


def test_skill_creation():
    skill = Skill(
        1,
        "Python Programming",
        "Programming",
        "Learn Python from basics"
    )

    assert skill.skill_id == 1
    assert skill.skill_name == "Python Programming"
    assert skill.category == "Programming"
    assert skill.description == "Learn Python from basics"


def test_update_description():
    skill = Skill(
        1,
        "Python Programming",
        "Programming",
        "Learn Python from basics"
    )

    skill.update_description(
        "Learn Python, OOP and Data Structures"
    )

    assert skill.description == "Learn Python, OOP and Data Structures"
