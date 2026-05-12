from die import Die
from player import *

def main():
    class_type = "fighter"
    if class_type == "barbarian":
        player = Barbarian()
    elif class_type == "bard":
        player = Bard()
    elif class_type == "cleric":
        player = Cleric()
    elif class_type == "fighter":
        player = Fighter()
    elif class_type == "druid":
        player = Druid()
    elif class_type == "monk":
        player = Monk()
    elif class_type == "paladin":
        player = Paladin()
    elif class_type == "ranger":
        player = Ranger()
    elif class_type == "rogue":
        player = Rogue()
    elif class_type == "warlock":
        player = Warlock()
    elif class_type == "wizard":
        player = Wizard()
    else:
        raise Exception("Not a valid option")
    
    player.create_stats()
    player.assign_scores()
    print(f"Making a {class_type.upper()}")
    print(f"Strength: {player.str}")
    print(f"Dexterity: {player.dex}")
    print(f"Constitution: {player.con}")
    print(f"Intelligence: {player.int}")
    print(f"Wisdom: {player.wis}")
    print(f"Charisma: {player.cha}")
    print(f"You may choose {player.skill_num} skills from the following: {player.skill_list}")




main()