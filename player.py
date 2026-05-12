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
        
        
class Barbarian(Player):
    def __init__(self):
        super.__init__(self)
        self.skill_list = ["Animal Handling", "Athletics", "Intimidation", "Nature", "Perception", "Survival"]
        self.skill_num = 2
    
    def assign_scores(self):
        temp_scores = self.scores.copy()
        temp_scores.sort()
        self.str = temp_scores.pop()
        self.con = temp_scores.pop()
        self.dex = temp_scores.pop()
        self.wis = temp_scores.pop()
        self.cha = temp_scores.pop()
        self.int = temp_scores.pop()

class Bard(Player):
    def __init__(self):
        super().__init__()
        self.skill_list = ["Any"]
        self.skill_num = 3
    
    def assign_scores(self):
        temp_scores = self.scores.copy()
        temp_scores.sort()
        self.cha = temp_scores.pop()
        self.dex = temp_scores.pop()
        self.wis = temp_scores.pop()
        self.con = temp_scores.pop()
        self.int = temp_scores.pop()
        self.str = temp_scores.pop()

class Cleric(Player):
    def __init__(self):
        super().__init__()
        self.skill_list = ["History", "Insight", "Medicine", "Persuasion", "Religion"]
        self.skill_num = 2
    
    def assign_scores(self):
        temp_scores = self.scores.copy()
        temp_scores.sort()
        self.wis = temp_scores.pop()
        self.con = temp_scores.pop()
        self.str = temp_scores.pop()
        self.int = temp_scores.pop()
        self.cha = temp_scores.pop()
        self.dex = temp_scores.pop()

class Druid(Player):
    def __init__(self):
        super().__init__()
        self.skill_list = ["Arcana", "Animal Handling", "Insight", "Medicine", "Nature", "Perception", "Religion", "Survival"]
        self.skill_num = 2
    
    def assign_scores(self):
        temp_scores = self.scores.copy()
        temp_scores.sort()
        self.wis = temp_scores.pop()
        self.con = temp_scores.pop()
        self.int = temp_scores.pop()
        self.cha = temp_scores.pop()
        self.dex = temp_scores.pop()
        self.str = temp_scores.pop()

class Fighter(Player):
    def __init__(self):
        super().__init__()
        self.skill_list = ["Acrobatics", "Animal Handling", "Athletics", "History", "Insight", "Intimidation", "Perception", "Survival"]
        self.skill_num = 2
    
    def assign_scores(self):
        temp_scores = self.scores.copy()
        temp_scores.sort()
        self.str = temp_scores.pop()
        self.dex = temp_scores.pop()
        self.con = temp_scores.pop()
        self.int = temp_scores.pop()
        self.wis = temp_scores.pop()
        self.cha = temp_scores.pop()

class Monk(Player):
    def __init__(self):
        super().__init__()
        self.skill_list = ["Acrobatics", "Athletics", "History", "Insight", "Religion", "Stealth"]
        self.skill_num = 2
    
    def assign_scores(self):
        temp_scores = self.scores.copy()
        temp_scores.sort()
        self.dex = temp_scores.pop()
        self.wis = temp_scores.pop()
        self.con = temp_scores.pop()
        self.int = temp_scores.pop()
        self.cha = temp_scores.pop()
        self.str = temp_scores.pop()

class Paladin(Player):
    def __init__(self):
        super().__init__()
        self.skill_list = ["Athletics", "Insight", "Intimidation", "Medicine", "Persuasion", "Religion"]
        self.skill_num = 2
    
    def assign_scores(self):
        temp_scores = self.scores.copy()
        temp_scores.sort()
        self.str = temp_scores.pop()
        self.cha = temp_scores.pop()
        self.con = temp_scores.pop()
        self.wis = temp_scores.pop()
        self.int = temp_scores.pop()
        self.dex = temp_scores.pop()

class Ranger(Player):
    def __init__(self):
        super().__init__()
        self.skill_list = ["Animal Handling", "Athletics", "Insight", "Investigation", "Nature", "Perception", "Stealth", "Survival"]
        self.skill_num = 3
    
    def assign_scores(self):
        temp_scores = self.scores.copy()
        temp_scores.sort()
        self.dex = temp_scores.pop()
        self.wis = temp_scores.pop()
        self.con = temp_scores.pop()
        self.str = temp_scores.pop()
        self.cha = temp_scores.pop()
        self.int = temp_scores.pop()

class Rogue(Player):
    def __init__(self):
        super().__init__()
        self.skill_list = ["Acrobatics", "Athletics", "Deception", "Insight", "Intimidation", "Investigation", "Perception", "Performance", "Persuasion", "Sleight of Hand", "Stealth"]
        self.skill_num = 4
    
    def assign_scores(self):
        temp_scores = self.scores.copy()
        temp_scores.sort()
        self.dex = temp_scores.pop()
        self.cha = temp_scores.pop()
        self.wis = temp_scores.pop()
        self.int = temp_scores.pop()
        self.con = temp_scores.pop()
        self.str = temp_scores.pop()

class Sorcerer(Player):
    def __init__(self):
        super().__init__()
        self.skill_list = ["Arcana", "Deception", "Insight", "Intimidation", "Persuasion", "Religion"]
        self.skill_num = 2
    
    def assign_scores(self):
        temp_scores = self.scores.copy()
        temp_scores.sort()
        self.cha = temp_scores.pop()
        self.con = temp_scores.pop()
        self.dex = temp_scores.pop()
        self.wis = temp_scores.pop()
        self.int = temp_scores.pop()
        self.str = temp_scores.pop()

class Warlock(Player):
    def __init__(self):
        super().__init__()
        self.skill_list = ["Arcana", "Deception", "History", "Intimidation", "Investigation", "Nature", "Religion"]
        self.skill_num = 2
    
    def assign_scores(self):
        temp_scores = self.scores.copy()
        temp_scores.sort()
        self.cha = temp_scores.pop()
        self.con = temp_scores.pop()
        self.dex = temp_scores.pop()
        self.int = temp_scores.pop()
        self.str = temp_scores.pop()
        self.wis = temp_scores.pop()

class Wizard(Player):
    def __init__(self):
        super().__init__()
        self.skill_list = ["Arcana", "History", "Insight", "Investigation", "Medicine", "Religion"]
        self.skill_num = 2
    
    def assign_scores(self):
        temp_scores = self.scores.copy()
        temp_scores.sort()
        self.int = temp_scores.pop()
        self.con = temp_scores.pop()
        self.dex = temp_scores.pop()
        self.cha = temp_scores.pop()
        self.wis = temp_scores.pop()
        self.str = temp_scores.pop()


        

