from die import Die
from player import *

def main():
    print("Classes are Barbarian, Bard, Cleric, Druid, Fighter, Monk, Paladin, Ranger, Rogue, Warlock, and Wizard")
    class_type = input("Please select your class: ").lower()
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
    level = int(input("Select a level between 1 and 20: "))
    if level < 1 or level > 20:
        raise Exception("Outside playable level range")
    player.level = level
    background = input("Select a background of either Acolyte, Charlatan, Criminal, Entertainer, Folk Hero, Guild Artisan, Hermit, Noble, Outlander, Sage, Sailor, Soldier, or Urchin:\n").lower()
    background_skills = player.find_background_skills(background)
    character_race = input("Select from Human, Dwarf, Elf, Halfling, Dragonborn, Gnome, Half-Elf, Half-Orc, or Tiefling: ")
    player.create_stats()
    player.assign_scores()
    player.racial_bonuses(character_race.lower())
    player.asi_by_level()
    player.roll_health()
    player.set_armor()
    print(f"Making a(n) {character_race.upper()} {class_type.upper()}")
    print(f"Strength: {player.str}")
    print(f"Dexterity: {player.dex}")
    print(f"Constitution: {player.con}")
    print(f"Intelligence: {player.int}")
    print(f"Wisdom: {player.wis}")
    print(f"Charisma: {player.cha}")
    print(f"Your hit point maximum is {player.health}")
    print(f"You have an armor class of {player.armor}")
    print(f"You have a speed of {player.speed}")
    print(f"You receive the following skills from your {background.upper()} background: {background_skills}")
    print(f"You may choose {player.skill_num} skills from the following: {player.skill_list}")




main()