from die import Die
from player import *

def main():
    print("Classes are Barbarian, Bard, Cleric, Druid, Fighter, Monk, Paladin, Ranger, Rogue, Warlock, and Wizard")
    class_type = input("Please select your class: ").lower()
    valid_class = False
    class_list = ["barbarian","bard", "cleric", "druid", "fighter", "monk", "paladin", "ranger", "rogue", "warlock", "wizard"]
    while not valid_class:
        if class_type in class_list:
            valid_class = True
        else:
            print("Not a valid class. Make another selection")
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
    valid_level = False
    level = convert_level_to_int(input("Select a level between 1 and 20: "))
    while not valid_level:
        if 1 <= level <= 20:
            valid_level = True
        else:
            print("Outside playable range, or not a valid input")
            level = convert_level_to_int(input("Select a level between 1 and 20: "))
    player.level = level
    valid_background = False
    background_list = ["acolyte", "charlatan", "criminal", "entertainer", "folk hero", "guild artisan", "hermit", "noble", "outlander", "sage", "sailor", "soldier", "urchin"]
    background = input("Select a background of either Acolyte, Charlatan, Criminal, Entertainer, Folk Hero, Guild Artisan, Hermit, Noble, Outlander, Sage, Sailor, Soldier, or Urchin:\n").lower()
    while not valid_background:
        if background in background_list:
            valid_background = True
        else:
            print("Not a valid option")
            background = input("Select a background of either Acolyte, Charlatan, Criminal, Entertainer, Folk Hero, Guild Artisan, Hermit, Noble, Outlander, Sage, Sailor, Soldier, or Urchin:\n").lower()
    background_skills = player.find_background_skills(background)
    valid_race = False
    race_list = ["human", "dwarf", "elf", "halfling", "dragonborn", "gnome", "half-elf", "half-orc", "tiefling"]
    character_race = input("Select from Human, Dwarf, Elf, Halfling, Dragonborn, Gnome, Half-Elf, Half-Orc, or Tiefling: ").lower()
    while not valid_race:
        if character_race in race_list:
            valid_race = True
        else:
            print("Not a valid selection")
            character_race = input("Select from Human, Dwarf, Elf, Halfling, Dragonborn, Gnome, Half-Elf, Half-Orc, or Tiefling: ").lower()

    player.create_stats()
    player.assign_scores()
    player.racial_bonuses(character_race)
    player.asi_by_level()
    player.roll_health()
    player.set_armor()
    print(f"Making a(n) {character_race.upper()} {class_type.upper()}")
    print(f"Strength: {player.str} (modifier of {player.find_modifier(player.str)})")
    print(f"Dexterity: {player.dex} (modifier of {player.find_modifier(player.dex)})")
    print(f"Constitution: {player.con} (modifier of {player.find_modifier(player.con)})")
    print(f"Intelligence: {player.int} (modifier of {player.find_modifier(player.int)})")
    print(f"Wisdom: {player.wis} (modifier of {player.find_modifier(player.wis)})")
    print(f"Charisma: {player.cha} (modifier of {player.find_modifier(player.cha)})")
    print(f"Your hit point maximum is {player.health}")
    print(f"You have an armor class of {player.armor} from {player.armor_type}")
    print(f"You have a speed of {player.speed}")
    print(f"You receive the following skills from your {background.upper()} background: {background_skills}")
    print(f"You may choose {player.skill_num} skills from the following: {player.skill_list}")
    print(f"Your notable class feature(s): {player.feature}")


def convert_level_to_int(level):
    if str.isdigit(level):
        return int(level)
    else:
        level = level.lower()
        if level == "one":
            return 1
        elif level == "two":
            return 2
        elif level == "three":
            return 3
        elif level == "four":
            return 4
        elif level == "five":
            return 5
        elif level == "six":
            return 6
        elif level == "seven":
            return 7
        elif level == "eight":
            return 8
        elif level == "nine":
            return 9
        elif level == "ten":
            return 10
        elif level == "eleven":
            return 11
        elif level == "twelve":
            return 12
        elif level == "thirteen":
            return 13
        elif level == "fourteen":
            return 14
        elif level == "fifteen":
            return 15
        elif level == "sixteen":
            return 16
        elif level == "seventeen":
            return 17
        elif level == "eighteen":
            return 18
        elif level == "nineteen":
            return 19
        elif level == "twenty":
            return 20
        else:
            return 0

main()