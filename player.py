from die import Die


class Player:

    def __init__(self):
        self.str = 0
        self.dex = 0
        self.con = 0
        self.int = 0
        self.wis = 0
        self.cha = 0
        self.scores = []
        self.hit_die = 1
        self.health = 0
        self.level = 1
        self.speed = 0
        self.armor = 10
        self.armor_type = ""
        self.feature = ""
        
         
    
    def create_stats(self):
        """Creates a stat numbers using the 4d6 drop lowest method"""
        primary_die = Die()
        for j in range(0,6):
            d6_results = []
            for i in range(0,4):
                d6_results.append(primary_die.roll())
            d6_results.sort()
            self.scores.append(sum(d6_results[1:]))
        
    def assign_scores(self):
        """Method overridding by inherited classes that assign ability scores partially based on quick-build recommendations"""
        #Yeah, inherited classes ended up being the way to go
        pass
    
    def roll_health(self):
        """This method updates the hit point maximum. It rolls the hit die for all levels above 1"""
        con_mod = self.find_modifier(self.con)
        self.health += self.hit_die + con_mod
        if (self.health) <= 0:
            self.health = 1
        if self.level > 1:
            hit_die = Die(self.hit_die)
            for i in range(1,self.level - 1):
                level_result = hit_die.roll() + con_mod
                if level_result <= 0:
                    level_result = 1
                self.health += level_result

    def find_modifier(self, ability_score):
        """This method returns the ability modifier"""
        ability_mod = (ability_score - 10) // 2
        return ability_mod 
    
    def find_background_skills(self, background):
        """Returns the list of skill proficiencies acquired from the character's background"""
        if background == "acolyte":
            return ["Insight", "Religion"]
        elif background == "charlatan":
            return ["Deception", "Sleight of Hand"]
        elif background == "criminal":
            return ["Deception", "Stealth"]
        elif background == "entertainer":
            return ["Acrobatics", "Performer"]
        elif background == "folk hero":
            return ["Animal Handlind", "Survival"]
        elif background == "guild artisan":
            return ["Insight", "Persuasion"]
        elif background == "hermit":
            return ["Medicine", "Religion"]
        elif background == "noble":
            return ["History", "Persuasion"]
        elif background == "outlander":
            return ["Athletics", "Survival"]
        elif background == "sage":
            return ["Arcana", "History"]
        elif background == "sailor":
            return ["Athletics", "Perception"]
        elif background == "soldier":
            return ["Athletics", "Intimidation"]
        elif background == "urchin":
            return ["Sleight of Hand", "Stealth"]
        else:
            raise Exception("Invalid background choice")
        
    def ability_score_increase(self, ability, amount):
        if ability == "strength":
            self.str += amount
        elif ability == "dexterity":
            self.dex += amount
        elif ability == "constitution":
            self.con += amount
        elif ability == "intelligence":
            self.int += amount
        elif ability == "wisdom":
            self.wis += amount
        elif ability == "charisma":
            self.cha += amount
    
    def asi_by_level(self):
        if self.level >= 4:
            self.find_ability_to_increase()
        if self.level >= 8:
            self.find_ability_to_increase()
        if self.level >= 12:
            self.find_ability_to_increase()
        if self.level >= 16:
            self.find_ability_to_increase()
        if self.level >= 19:
            self.find_ability_to_increase()

    def find_ability_to_increase(self):
        pass

    def racial_bonuses(self, race):
        """Increases Ability scores based on selected character race (2024 rules have updated the terminology to Species)"""
        subrace = ""
        valid_subrace = False
        if race == "human":
            #Sorry, no variant human here. 
            self.str += 1
            self.dex += 1
            self.con += 1
            self.int += 1
            self.wis += 1
            self.cha += 1
            self.speed = 30
        elif race == "dwarf":
            self.con += 2
            self.speed = 25
            subrace = input("Select Hill or Mountain: ").lower()
            while not valid_subrace:
                if subrace == "hill" or subrace == "mountain":
                    valid_subrace = True
                else:
                    print("Not a valid option")
                    subrace = input("Select Hill or Mountain: ").lower()
            if subrace == "hill":
                self.wis += 1
                self.health += self.level
            elif subrace == "mountain":
                self.str += 2
        elif race == "elf":
            self.dex += 2
            self.speed = 30
            subrace = input("Select High, Wood, or Drow: ").lower()
            while not valid_subrace:
                if subrace == "high" or subrace == "wood" or subrace == "drow":
                    valid_subrace = True
                else:
                    print("Not a valid option")
                    subrace = input("Select High, Wood, or Drow: ").lower()

            if subrace == "high":
                self.int += 1
            elif subrace == "wood":
                self.wis += 1
                self.speed = 35
            elif subrace == "drow":
                self.cha += 1
        elif race == "halfling":
            self.dex += 2
            self.speed = 25
            subrace = input("Select Lightfoot or Stout").lower()
            while not valid_subrace:
                if subrace == "lightfoot" or subrace == "stout":
                    valid_subrace = True
                else:
                    print("Not a valid option")
                    subrace = input("Select Lightfoot or Stout").lower()
            if subrace == "lightfoot":
                self.cha += 1
            elif subrace == "stout":
                self.con += 1
        elif race == "dragonborn":
            self.str += 2
            self.cha += 1
            self.speed = 30
        elif race == "gnome":
            self.int += 2
            self.speed = 25
            subrace = input("Select Forest or Rock: ").lower()
            while not valid_subrace:
                if subrace == "forest" or subrace == "rock":
                    valid_subrace = True
                else:
                    print("Not a valid option")
                    subrace = input("Select Forest or Rock: ").lower()
            if subrace == "forest":
                self.dex += 1
            elif subrace == "rock":
                self.con += 1
        elif race == "half-elf":
            self.cha += 2
            valid_choice_1 = False
            valid_choice_2 = False
            ability_list = ["strength", "dexterity", "constitution", "wisdom", "intelligence"]
            choice_1 = input("Select Strength, Dexterity, Constitution, Wisdom, or Intelligence: ").lower()
            while not valid_choice_1:
                if choice_1 in ability_list:
                    valid_choice_1 = True
                else:
                    print("Not a valid option")
                    choice_1 = input("Select Strength, Dexterity, Constitution, Wisdom, or Intelligence: ").lower()
            choice_2 = input("Select another ability score from the previous list, besides what you've already chosen: ").lower()
            while not valid_choice_2:
                if choice_2 == choice_1:
                    print("Cannot be the same as previous choice")
                    choice_2 = input("Select another ability score from the previous list, besides what you've already chosen: ").lower()
                elif choice_2 in ability_list:
                    valid_choice_2 = True
                else:
                    print("Not a valid option")
                    choice_2 = input("Select another ability score from the previous list, besides what you've already chosen: ").lower()

            if choice_1 == "strength" or choice_2 == "strength":
                self.str += 1
            if choice_1 == "dexterity" or choice_2 == "dexterity":
                self.dex += 1
            if choice_1 == "consitution" or choice_2 == "constitution":
                self.con += 1
            if choice_1 == "wisdom" or choice_2 == "wisdom":
                self.wis += 1
            if choice_2 == "intelligence" or choice_1 == "intelligence":
                self.int += 1
            self.speed = 30
        elif race == "half-orc":
            self.str += 2
            self.con += 1
            self.speed = 30
        elif race == "tiefling":
            self.int += 1
            self.cha += 2
            self.speed = 30
    
    def set_armor(self):
        #This gets overwritten by the individual classes. The armor class gets set to the highest number based on starting equipment, or what it would be using a class feature like Unarmored Defense
        pass
        
class Barbarian(Player):
    def __init__(self):
        super().__init__()
        self.skill_list = ["Animal Handling", "Athletics", "Intimidation", "Nature", "Perception", "Survival"]
        self.skill_num = 2
        self.hit_die = 12
        self.feature = "Rage"
    
    def assign_scores(self):
        temp_scores = self.scores.copy()
        temp_scores.sort()
        self.str = temp_scores.pop()
        self.con = temp_scores.pop()
        self.dex = temp_scores.pop()
        self.wis = temp_scores.pop()
        self.cha = temp_scores.pop()
        self.int = temp_scores.pop()
    
    def asi_by_level(self):
        #At level 5, Barbarians get the Fast Movement Feature
        super().asi_by_level()
        if self.level >= 5:
            self.speed += 10
        if self.level == 20:
            self.str += 4
            self.con += 4
    
    def find_ability_to_increase(self):
        #This is meant to prioritize the most important ability scores, and prioritize making even number increases
        if self.str <= 18 and self.str % 2 == 0:
            self.ability_score_increase("strength", 2)
        elif self.str <= 19  and self.str % 2 != 0:
            if self.con <= 18 and self.con % 2 == 0:
                self.ability_score_increase("constitution", 2)
            elif self.con <= 19 and self.con % 2 != 0:
                self.ability_score_increase("strength",1)
                self.ability_score_increase("constitution", 1)
            elif self.con == 20 and self.dex <= 19 and self.dex % 2 != 0:
                self.ability_score_increase("strength", 1)
                self.ability_score_increase("dexterity", 1)
            else:
                self.ability_score_increase("dexterity", 2)
        elif self.str == 20 and self.con < 20:
            if self.con % 2 == 0:
                self.ability_score_increase("constitution", 2)
            elif self.con % 2 != 0:
                if self.dex < 20 and self.dex % 2 == 0:
                    self.ability_score_increase("dexterity", 2)
                elif self.dex < 20 and self.dex %2 != 0:
                    self.ability_score_increase("constitution",1)
                    self.ability_score_increase("dexterity",1)
        elif self.str == 20 and self.con == 20:
            if self.dex < 20 and self.dex % 2 == 0:
                self.ability_score_increase("dexterity",2)
            elif self.dex < 20 and self.dex %2 != 0:
                if self.wis % 2 == 0:
                    self.ability_score_increase("wisdom",2)
                else:
                    self.ability_score_increase("dexterity",1)
                    self.ability_score_increase("wisdom",1)
        else:
            if self.wis % 2 == 0:
                self.ability_score_increase("wisdom",2)
            else:
                self.ability_score_increase("wisdom",1)
                self.ability_score_increase("charisma",1)

    def set_armor(self):
        self.set_armor += self.find_modifier(self.dex) + self.find_modifier(self.con)
        self.armor_type = "Unarmored Defense" 

class Bard(Player):
    def __init__(self):
        super().__init__()
        self.skill_list = ["Any"]
        self.skill_num = 3
        self.hit_die = 8
        self.feature = "Bardic Inspiration"
    
    def assign_scores(self):
        temp_scores = self.scores.copy()
        temp_scores.sort()
        self.cha = temp_scores.pop()
        self.dex = temp_scores.pop()
        self.wis = temp_scores.pop()
        self.con = temp_scores.pop()
        self.int = temp_scores.pop()
        self.str = temp_scores.pop()
    
    def find_ability_to_increase(self):
        if self.cha <= 18 and self.cha % 2 == 0:
            self.ability_score_increase("charisma", 2)
        elif self.cha <= 19  and self.cha % 2 != 0:
            if self.dex <= 18 and self.dex % 2 == 0:
                self.ability_score_increase("dexterity", 2)
            elif self.dex <= 19 and self.dex % 2 != 0:
                self.ability_score_increase("charisma",1)
                self.ability_score_increase("dexterity", 1)
            elif self.dex == 20 and self.wis <= 19 and self.wis % 2 != 0:
                self.ability_score_increase("charisma", 1)
                self.ability_score_increase("wisdom", 1)
            else:
                self.ability_score_increase("wisdom", 2)
        elif self.cha == 20 and self.dex < 20:
            if self.dex % 2 == 0:
                self.ability_score_increase("dexterity", 2)
            elif self.dex % 2 != 0:
                if self.wis < 20 and self.wis % 2 == 0:
                    self.ability_score_increase("wisdom", 2)
                elif self.wis < 20 and self.wis %2 != 0:
                    self.ability_score_increase("wisdom",1)
                    self.ability_score_increase("dexterity",1)
        elif self.cha == 20 and self.dex == 20:
            if self.wis < 20 and self.wis % 2 == 0:
                self.ability_score_increase("wisdom",2)
            elif self.wis < 20 and self.wis %2 != 0:
                if self.con % 2 == 0:
                    self.ability_score_increase("constitution",2)
                else:
                    self.ability_score_increase("constitution",1)
                    self.ability_score_increase("wisdom",1)
        else:
            if self.con % 2 == 0:
                self.ability_score_increase("constitution",2)
            else:
                self.ability_score_increase("constitution",1)
                self.ability_score_increase("intelligence",1)
    
    def set_armor(self):
        self.armor = 11 + self.find_modifier(self.dex)
        self.armor_type = "Leather Armor"

class Cleric(Player):
    def __init__(self):
        super().__init__()
        self.skill_list = ["History", "Insight", "Medicine", "Persuasion", "Religion"]
        self.skill_num = 2
        self.hit_die = 8
        self.feature = "Channel Divinity"
    
    def assign_scores(self):
        temp_scores = self.scores.copy()
        temp_scores.sort()
        self.wis = temp_scores.pop()
        self.con = temp_scores.pop()
        self.str = temp_scores.pop()
        self.int = temp_scores.pop()
        self.cha = temp_scores.pop()
        self.dex = temp_scores.pop()
    
    def find_ability_to_increase(self):
        if self.wis <= 18 and self.wis % 2 == 0:
            self.ability_score_increase("wisdom", 2)
        elif self.wis <= 19  and self.wis % 2 != 0:
            if self.con <= 18 and self.con % 2 == 0:
                self.ability_score_increase("constitution", 2)
            elif self.con <= 19 and self.con % 2 != 0:
                self.ability_score_increase("wisdom",1)
                self.ability_score_increase("constitution", 1)
            elif self.con == 20 and self.str <= 19 and self.str % 2 != 0:
                self.ability_score_increase("wisdom", 1)
                self.ability_score_increase("strength", 1)
            else:
                self.ability_score_increase("strength", 2)
        elif self.wis == 20 and self.con < 20:
            if self.con % 2 == 0:
                self.ability_score_increase("constitution", 2)
            elif self.con % 2 != 0:
                if self.str < 20 and self.str % 2 == 0:
                    self.ability_score_increase("strength", 2)
                elif self.str < 20 and self.str %2 != 0:
                    self.ability_score_increase("strength",1)
                    self.ability_score_increase("constitution",1)
        elif self.wis == 20 and self.con == 20:
            if self.str < 20 and self.str % 2 == 0:
                self.ability_score_increase("strength",2)
            elif self.str < 20 and self.str %2 != 0:
                if self.int % 2 == 0:
                    self.ability_score_increase("intelligence",2)
                else:
                    self.ability_score_increase("intelligence",1)
                    self.ability_score_increase("strength",1)
        else:
            if self.int % 2 == 0:
                self.ability_score_increase("intelligence",2)
            else:
                self.ability_score_increase("charisma",1)
                self.ability_score_increase("intelligence",1)
    
    def set_armor(self):
        dex_mod = self.find_modifier(self.dex)
        leather_armor = 11 + dex_mod
        if dex_mod > 2:
            scale_mail = 14 + 2
        else:
            scale_mail = 14 + dex_mod
        if leather_armor > scale_mail:
            self.armor = leather_armor
            self.armor_type = "Leather Armor"
        else:
            self.armor = scale_mail
            self.armor_type = "Scale Mail"

class Druid(Player):
    def __init__(self):
        super().__init__()
        self.skill_list = ["Arcana", "Animal Handling", "Insight", "Medicine", "Nature", "Perception", "Religion", "Survival"]
        self.skill_num = 2
        self.hit_die = 8
        self.feature = "Wildshape"
    
    def assign_scores(self):
        temp_scores = self.scores.copy()
        temp_scores.sort()
        self.wis = temp_scores.pop()
        self.con = temp_scores.pop()
        self.int = temp_scores.pop()
        self.cha = temp_scores.pop()
        self.dex = temp_scores.pop()
        self.str = temp_scores.pop()
    
    def find_ability_to_increase(self):
        if self.wis <= 18 and self.wis % 2 == 0:
            self.ability_score_increase("wisdom", 2)
        elif self.wis <= 19  and self.wis % 2 != 0:
            if self.con <= 18 and self.con % 2 == 0:
                self.ability_score_increase("constitution", 2)
            elif self.con <= 19 and self.con % 2 != 0:
                self.ability_score_increase("wisdom",1)
                self.ability_score_increase("constitution", 1)
            elif self.con == 20 and self.int <= 19 and self.int % 2 != 0:
                self.ability_score_increase("wisdom", 1)
                self.ability_score_increase("intelligence", 1)
            else:
                self.ability_score_increase("intelligence", 2)
        elif self.wis == 20 and self.con < 20:
            if self.con % 2 == 0:
                self.ability_score_increase("constitution", 2)
            elif self.con % 2 != 0:
                if self.int < 20 and self.int % 2 == 0:
                    self.ability_score_increase("intelligence", 2)
                elif self.int < 20 and self.int %2 != 0:
                    self.ability_score_increase("intelligence",1)
                    self.ability_score_increase("constitution",1)
        elif self.wis == 20 and self.con == 20:
            if self.int < 20 and self.int % 2 == 0:
                self.ability_score_increase("intelligence",2)
            elif self.int < 20 and self.int %2 != 0:
                if self.cha % 2 == 0:
                    self.ability_score_increase("charisma",2)
                else:
                    self.ability_score_increase("charisma",1)
                    self.ability_score_increase("intelligence",1)
        else:
            if self.cha % 2 == 0:
                self.ability_score_increase("charisma",2)
            else:
                self.ability_score_increase("dexterity",1)
                self.ability_score_increase("charisma",1)
    
    def set_armor(self):
        self.armor = 11 + self.find_modifier(self.dex)
        self.armor_type = "Leather Armor"

class Fighter(Player):
    def __init__(self):
        super().__init__()
        self.skill_list = ["Acrobatics", "Animal Handling", "Athletics", "History", "Insight", "Intimidation", "Perception", "Survival"]
        self.skill_num = 2
        self.hit_die = 10
        self.feature = "Second Wind and Action Surge"
    
    def assign_scores(self):
        temp_scores = self.scores.copy()
        temp_scores.sort()
        self.str = temp_scores.pop()
        self.dex = temp_scores.pop()
        self.con = temp_scores.pop()
        self.int = temp_scores.pop()
        self.wis = temp_scores.pop()
        self.cha = temp_scores.pop()
    
    def asi_by_level(self):
        super().asi_by_level()
        if self.level >= 6:
            self.find_ability_to_increase()
        if self.level >= 14:
            self.find_ability_to_increase()
    
    def find_ability_to_increase(self):
        #str, dex, con, int, wis
        if self.str <= 18 and self.str % 2 == 0:
            self.ability_score_increase("strength", 2)
        elif self.str <= 19  and self.str % 2 != 0:
            if self.dex <= 18 and self.dex % 2 == 0:
                self.ability_score_increase("dexterity", 2)
            elif self.dex <= 19 and self.dex % 2 != 0:
                self.ability_score_increase("strength",1)
                self.ability_score_increase("dexterity", 1)
            elif self.dex == 20 and self.con <= 19 and self.con % 2 != 0:
                self.ability_score_increase("strength", 1)
                self.ability_score_increase("constitution", 1)
            else:
                self.ability_score_increase("constitution", 2)
        elif self.str == 20 and self.dex < 20:
            if self.dex % 2 == 0:
                self.ability_score_increase("dexterity", 2)
            elif self.dex % 2 != 0:
                if self.con < 20 and self.con % 2 == 0:
                    self.ability_score_increase("constitution", 2)
                elif self.con < 20 and self.con %2 != 0:
                    self.ability_score_increase("constitution",1)
                    self.ability_score_increase("dexterity",1)
        elif self.str == 20 and self.dex == 20:
            if self.con < 20 and self.con % 2 == 0:
                self.ability_score_increase("constitution",2)
            elif self.con < 20 and self.con %2 != 0:
                if self.int % 2 == 0:
                    self.ability_score_increase("intelligence",2)
                else:
                    self.ability_score_increase("intelligence",1)
                    self.ability_score_increase("constitution",1)
        else:
            if self.int % 2 == 0:
                self.ability_score_increase("intelligence",2)
            else:
                self.ability_score_increase("wisdom",1)
                self.ability_score_increase("intelligence",1)
    
    def set_armor(self):
        leather_armor = 11 + self.find_modifier(self.dex)
        chain_mail = 16
        if leather_armor > chain_mail:
            self.armor = leather_armor
            self.armor_type = "Leather Armor"
        else:
            self.armor = chain_mail
            self.armor_type = "Chain Mail"

class Monk(Player):
    def __init__(self):
        super().__init__()
        self.skill_list = ["Acrobatics", "Athletics", "History", "Insight", "Religion", "Stealth"]
        self.skill_num = 2
        self.hit_die = 8
        self.feature = "Martial Arts"
    
    def assign_scores(self):
        temp_scores = self.scores.copy()
        temp_scores.sort()
        self.dex = temp_scores.pop()
        self.wis = temp_scores.pop()
        self.con = temp_scores.pop()
        self.int = temp_scores.pop()
        self.cha = temp_scores.pop()
        self.str = temp_scores.pop()
    
    def asi_by_level(self):
        #In addition to ability score increases, Monks gain movement speed at different levels due to the Fast Movement feature
        super().asi_by_level()
        if self.level >= 2:
            self.speed += 10
        if self.level >= 6:
            self.speed += 5
        if self.level >= 10:
            self.speed += 5
        if self.level >= 14:
            self.speed += 5
        if self.level >= 18:
            self.speed += 5
    
    def find_ability_to_increase(self):
        #dex, wis, con, int, cha 
        if self.dex <= 18 and self.dex % 2 == 0:
            self.ability_score_increase("dexterity", 2)
        elif self.dex <= 19  and self.dex % 2 != 0:
            if self.wis <= 18 and self.wis % 2 == 0:
                self.ability_score_increase("wisdom", 2)
            elif self.wis <= 19 and self.wis % 2 != 0:
                self.ability_score_increase("dexterity",1)
                self.ability_score_increase("wisdom", 1)
            elif self.wis == 20 and self.con <= 19 and self.con % 2 != 0:
                self.ability_score_increase("dexterity", 1)
                self.ability_score_increase("constitution", 1)
            else:
                self.ability_score_increase("constitution", 2)
        elif self.dex == 20 and self.wis < 20:
            if self.wis % 2 == 0:
                self.ability_score_increase("wisdom", 2)
            elif self.wis % 2 != 0:
                if self.con < 20 and self.con % 2 == 0:
                    self.ability_score_increase("constitution", 2)
                elif self.con < 20 and self.con %2 != 0:
                    self.ability_score_increase("constitution",1)
                    self.ability_score_increase("wisdom",1)
        elif self.dex == 20 and self.wis == 20:
            if self.con < 20 and self.con % 2 == 0:
                self.ability_score_increase("constitution",2)
            elif self.con < 20 and self.con %2 != 0:
                if self.int % 2 == 0:
                    self.ability_score_increase("intelligence",2)
                else:
                    self.ability_score_increase("intelligence",1)
                    self.ability_score_increase("constitution",1)
        else:
            if self.int % 2 == 0:
                self.ability_score_increase("intelligence",2)
            else:
                self.ability_score_increase("charisma",1)
                self.ability_score_increase("intelligence",1)
    
    def set_armor(self):
        self.armor += self.find_modifier(self.dex) + self.find_modifier(self.wis)
        self.armor_type = "Unarmored Defense"

class Paladin(Player):
    def __init__(self):
        super().__init__()
        self.skill_list = ["Athletics", "Insight", "Intimidation", "Medicine", "Persuasion", "Religion"]
        self.skill_num = 2
        self.hit_die = 10
        self.feature = "Divine Smite"
    
    def assign_scores(self):
        temp_scores = self.scores.copy()
        temp_scores.sort()
        self.str = temp_scores.pop()
        self.cha = temp_scores.pop()
        self.con = temp_scores.pop()
        self.wis = temp_scores.pop()
        self.int = temp_scores.pop()
        self.dex = temp_scores.pop()

    def find_ability_to_increase(self):
        if self.str <= 18 and self.str % 2 == 0:
            self.ability_score_increase("strength", 2)
        elif self.str <= 19  and self.str % 2 != 0:
            if self.cha <= 18 and self.cha % 2 == 0:
                self.ability_score_increase("charisma", 2)
            elif self.cha <= 19 and self.cha % 2 != 0:
                self.ability_score_increase("strength",1)
                self.ability_score_increase("charisma", 1)
            elif self.cha == 20 and self.con <= 19 and self.con % 2 != 0:
                self.ability_score_increase("strength", 1)
                self.ability_score_increase("constitution", 1)
            else:
                self.ability_score_increase("constitution", 2)
        elif self.str == 20 and self.cha < 20:
            if self.cha % 2 == 0:
                self.ability_score_increase("charisma", 2)
            elif self.cha % 2 != 0:
                if self.con < 20 and self.con % 2 == 0:
                    self.ability_score_increase("constitution", 2)
                elif self.con < 20 and self.con %2 != 0:
                    self.ability_score_increase("constitution",1)
                    self.ability_score_increase("charisma",1)
        elif self.str == 20 and self.cha == 20:
            if self.con < 20 and self.con % 2 == 0:
                self.ability_score_increase("constitution",2)
            elif self.con < 20 and self.con %2 != 0:
                if self.wis % 2 == 0:
                    self.ability_score_increase("wisdom",2)
                else:
                    self.ability_score_increase("wisdom",1)
                    self.ability_score_increase("constitution",1)
        else:
            if self.wis % 2 == 0:
                self.ability_score_increase("wisdom",2)
            else:
                self.ability_score_increase("intelligence",1)
                self.ability_score_increase("wisdom",1)

    def set_armor(self):
        self.armor = 16
        self.armor_type = "Chain Mail"

class Ranger(Player):
    def __init__(self):
        super().__init__()
        self.skill_list = ["Animal Handling", "Athletics", "Insight", "Investigation", "Nature", "Perception", "Stealth", "Survival"]
        self.skill_num = 3
        self.hit_die = 10
        self.feature = "Favored Enemy"
    
    def assign_scores(self):
        temp_scores = self.scores.copy()
        temp_scores.sort()
        self.dex = temp_scores.pop()
        self.wis = temp_scores.pop()
        self.con = temp_scores.pop()
        self.str = temp_scores.pop()
        self.cha = temp_scores.pop()
        self.int = temp_scores.pop()
    
    def find_ability_to_increase(self):
        
        if self.dex <= 18 and self.dex % 2 == 0:
            self.ability_score_increase("dexterity", 2)
        elif self.dex <= 19  and self.dex % 2 != 0:
            if self.wis <= 18 and self.wis % 2 == 0:
                self.ability_score_increase("wisdom", 2)
            elif self.wis <= 19 and self.wis % 2 != 0:
                self.ability_score_increase("dexterity",1)
                self.ability_score_increase("wisdom", 1)
            elif self.wis == 20 and self.con <= 19 and self.con % 2 != 0:
                self.ability_score_increase("dexterity", 1)
                self.ability_score_increase("constitution", 1)
            else:
                self.ability_score_increase("constitution", 2)
        elif self.dex == 20 and self.wis < 20:
            if self.wis % 2 == 0:
                self.ability_score_increase("wisdom", 2)
            elif self.wis % 2 != 0:
                if self.con < 20 and self.con % 2 == 0:
                    self.ability_score_increase("constitution", 2)
                elif self.con < 20 and self.con %2 != 0:
                    self.ability_score_increase("constitution",1)
                    self.ability_score_increase("wisdom",1)
        elif self.dex == 20 and self.wis == 20:
            if self.con < 20 and self.con % 2 == 0:
                self.ability_score_increase("constitution",2)
            elif self.con < 20 and self.con %2 != 0:
                if self.str % 2 == 0:
                    self.ability_score_increase("strength",2)
                else:
                    self.ability_score_increase("strength",1)
                    self.ability_score_increase("constitution",1)
        else:
            if self.str % 2 == 0:
                self.ability_score_increase("strength",2)
            else:
                self.ability_score_increase("charisma",1)
                self.ability_score_increase("strength",1)
    def set_armor(self):
        dex_mod = self.find_modifier(self.dex)
        leather_armor = 11 + dex_mod
        if dex_mod > 2:
            scale_mail = 14 + 2
        else:
            scale_mail = 14 + dex_mod
        if leather_armor > scale_mail:
            self.armor = leather_armor
            self.armor_type = "Leather Armor"
        else:
            self.armor = scale_mail
            self.armor_type = "Scale Mail"
    
    

class Rogue(Player):
    def __init__(self):
        super().__init__()
        self.skill_list = ["Acrobatics", "Athletics", "Deception", "Insight", "Intimidation", "Investigation", "Perception", "Performance", "Persuasion", "Sleight of Hand", "Stealth"]
        self.skill_num = 4
        self.hit_die = 8
        self.feature = "Sneak Attack"
    
    def assign_scores(self):
        temp_scores = self.scores.copy()
        temp_scores.sort()
        self.dex = temp_scores.pop()
        self.cha = temp_scores.pop()
        self.wis = temp_scores.pop()
        self.int = temp_scores.pop()
        self.con = temp_scores.pop()
        self.str = temp_scores.pop()
    
    def asi_by_level(self):
        super().asi_by_level()
        if self.level >= 10:
            self.find_ability_to_increase()
    
    def find_ability_to_increase(self):
        #dex, cha, wis, int, con 
        if self.dex <= 18 and self.dex % 2 == 0:
            self.ability_score_increase("dexterity", 2)
        elif self.dex <= 19  and self.dex % 2 != 0:
            if self.cha <= 18 and self.cha % 2 == 0:
                self.ability_score_increase("charisma", 2)
            elif self.cha <= 19 and self.cha % 2 != 0:
                self.ability_score_increase("dexterity",1)
                self.ability_score_increase("charisma", 1)
            elif self.cha == 20 and self.wis <= 19 and self.wis % 2 != 0:
                self.ability_score_increase("dexterity", 1)
                self.ability_score_increase("wisdom", 1)
            else:
                self.ability_score_increase("wisdom", 2)
        elif self.dex == 20 and self.cha < 20:
            if self.cha % 2 == 0:
                self.ability_score_increase("charisma", 2)
            elif self.cha % 2 != 0:
                if self.wis < 20 and self.wis % 2 == 0:
                    self.ability_score_increase("wisdom", 2)
                elif self.wis < 20 and self.wis %2 != 0:
                    self.ability_score_increase("wisdom",1)
                    self.ability_score_increase("charisma",1)
        elif self.dex == 20 and self.cha == 20:
            if self.wis < 20 and self.wis % 2 == 0:
                self.ability_score_increase("wisdom",2)
            elif self.wis < 20 and self.wis %2 != 0:
                if self.int % 2 == 0:
                    self.ability_score_increase("intelligence",2)
                else:
                    self.ability_score_increase("intelligence",1)
                    self.ability_score_increase("wisdom",1)
        else:
            if self.int % 2 == 0:
                self.ability_score_increase("intelligence",2)
            else:
                self.ability_score_increase("constitution",1)
                self.ability_score_increase("intelligence",1)
    
    def set_armor(self):
        self.armor = 11 + self.find_modifier(self.dex)
        self.armor_type = "Leather Armor"

class Sorcerer(Player):
    def __init__(self):
        super().__init__()
        self.skill_list = ["Arcana", "Deception", "Insight", "Intimidation", "Persuasion", "Religion"]
        self.skill_num = 2
        self.hit_die = 6
        self.feature = "Sorcery Points"
    
    def assign_scores(self):
        temp_scores = self.scores.copy()
        temp_scores.sort()
        self.cha = temp_scores.pop()
        self.con = temp_scores.pop()
        self.dex = temp_scores.pop()
        self.wis = temp_scores.pop()
        self.int = temp_scores.pop()
        self.str = temp_scores.pop()
    
    def find_ability_to_increase(self):
        #cha, con, dex, wis, int 
        if self.cha <= 18 and self.cha % 2 == 0:
            self.ability_score_increase("charisma", 2)
        elif self.cha <= 19  and self.cha % 2 != 0:
            if self.con <= 18 and self.con % 2 == 0:
                self.ability_score_increase("constitution", 2)
            elif self.con <= 19 and self.con % 2 != 0:
                self.ability_score_increase("charisma",1)
                self.ability_score_increase("constitution", 1)
            elif self.con == 20 and self.dex <= 19 and self.dex % 2 != 0:
                self.ability_score_increase("charisma", 1)
                self.ability_score_increase("dexterity", 1)
            else:
                self.ability_score_increase("dexterity", 2)
        elif self.cha == 20 and self.con < 20:
            if self.con % 2 == 0:
                self.ability_score_increase("constitution", 2)
            elif self.con % 2 != 0:
                if self.dex < 20 and self.dex % 2 == 0:
                    self.ability_score_increase("dexterity", 2)
                elif self.dex < 20 and self.dex %2 != 0:
                    self.ability_score_increase("dexterity",1)
                    self.ability_score_increase("constitution",1)
        elif self.cha == 20 and self.con == 20:
            if self.dex < 20 and self.dex % 2 == 0:
                self.ability_score_increase("dexterity",2)
            elif self.dex < 20 and self.dex %2 != 0:
                if self.wis % 2 == 0:
                    self.ability_score_increase("wisdom",2)
                else:
                    self.ability_score_increase("wisdom",1)
                    self.ability_score_increase("dexterity",1)
        else:
            if self.wis % 2 == 0:
                self.ability_score_increase("wisdom",2)
            else:
                self.ability_score_increase("intelligence",1)
                self.ability_score_increase("wisdom",1)
    
    def set_armor(self):
        self.armor += self.find_modifier(self.dex)
        self.armor = "Not Wearing Armor"

class Warlock(Player):
    def __init__(self):
        super().__init__()
        self.skill_list = ["Arcana", "Deception", "History", "Intimidation", "Investigation", "Nature", "Religion"]
        self.skill_num = 2
        self.hit_die = 8
        self.feature = "Eldritch Invocation"
    
    def assign_scores(self):
        temp_scores = self.scores.copy()
        temp_scores.sort()
        self.cha = temp_scores.pop()
        self.con = temp_scores.pop()
        self.dex = temp_scores.pop()
        self.int = temp_scores.pop()
        self.str = temp_scores.pop()
        self.wis = temp_scores.pop()
    
    def find_ability_to_increase(self):
        #cha, con, dex, int, str 
        if self.cha <= 18 and self.cha % 2 == 0:
            self.ability_score_increase("charisma", 2)
        elif self.cha <= 19  and self.cha % 2 != 0:
            if self.con <= 18 and self.con % 2 == 0:
                self.ability_score_increase("constitution", 2)
            elif self.con <= 19 and self.con % 2 != 0:
                self.ability_score_increase("charisma",1)
                self.ability_score_increase("constitution", 1)
            elif self.con == 20 and self.dex <= 19 and self.dex % 2 != 0:
                self.ability_score_increase("charisma", 1)
                self.ability_score_increase("dexterity", 1)
            else:
                self.ability_score_increase("dexterity", 2)
        elif self.cha == 20 and self.con < 20:
            if self.con % 2 == 0:
                self.ability_score_increase("constitution", 2)
            elif self.con % 2 != 0:
                if self.dex < 20 and self.dex % 2 == 0:
                    self.ability_score_increase("dexterity", 2)
                elif self.dex < 20 and self.dex %2 != 0:
                    self.ability_score_increase("dexterity",1)
                    self.ability_score_increase("constitution",1)
        elif self.cha == 20 and self.con == 20:
            if self.dex < 20 and self.dex % 2 == 0:
                self.ability_score_increase("dexterity",2)
            elif self.dex < 20 and self.dex %2 != 0:
                if self.int % 2 == 0:
                    self.ability_score_increase("intelligence",2)
                else:
                    self.ability_score_increase("intelligence",1)
                    self.ability_score_increase("dexterity",1)
        else:
            if self.int % 2 == 0:
                self.ability_score_increase("intelligence",2)
            else:
                self.ability_score_increase("strength",1)
                self.ability_score_increase("intelligence",1)
    def set_armor(self):
        self.armor = 11 + self.find_modifier(self.dex)
        self.armor_type = "Leather Armor"

class Wizard(Player):
    def __init__(self):
        super().__init__()
        self.skill_list = ["Arcana", "History", "Insight", "Investigation", "Medicine", "Religion"]
        self.skill_num = 2
        self.hit_die = 6
        self.feature = "Arcane Recovery and Spellbook"
    
    def assign_scores(self):
        temp_scores = self.scores.copy()
        temp_scores.sort()
        self.int = temp_scores.pop()
        self.con = temp_scores.pop()
        self.dex = temp_scores.pop()
        self.cha = temp_scores.pop()
        self.wis = temp_scores.pop()
        self.str = temp_scores.pop()
    
    def find_ability_to_increase(self):
        #cha->int, con, dex, wis->cha, int->wis 
        if self.int <= 18 and self.int % 2 == 0:
            self.ability_score_increase("intelligence", 2)
        elif self.int <= 19  and self.int % 2 != 0:
            if self.con <= 18 and self.con % 2 == 0:
                self.ability_score_increase("constitution", 2)
            elif self.con <= 19 and self.con % 2 != 0:
                self.ability_score_increase("intelligence",1)
                self.ability_score_increase("constitution", 1)
            elif self.con == 20 and self.dex <= 19 and self.dex % 2 != 0:
                self.ability_score_increase("intelligence", 1)
                self.ability_score_increase("dexterity", 1)
            else:
                self.ability_score_increase("dexterity", 2)
        elif self.int == 20 and self.con < 20:
            if self.con % 2 == 0:
                self.ability_score_increase("constitution", 2)
            elif self.con % 2 != 0:
                if self.dex < 20 and self.dex % 2 == 0:
                    self.ability_score_increase("dexterity", 2)
                elif self.dex < 20 and self.dex %2 != 0:
                    self.ability_score_increase("dexterity",1)
                    self.ability_score_increase("constitution",1)
        elif self.int == 20 and self.con == 20:
            if self.dex < 20 and self.dex % 2 == 0:
                self.ability_score_increase("dexterity",2)
            elif self.dex < 20 and self.dex %2 != 0:
                if self.cha % 2 == 0:
                    self.ability_score_increase("charisma",2)
                else:
                    self.ability_score_increase("charisma",1)
                    self.ability_score_increase("dexterity",1)
        else:
            if self.cha % 2 == 0:
                self.ability_score_increase("charisma",2)
            else:
                self.ability_score_increase("wisdom",1)
                self.ability_score_increase("charisma",1)
    def set_armor(self):
        self.armor += self.find_modifier(self.dex)
        self.armor_type = "Not Wearing Armor"


        

