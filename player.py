from die import Die
from enum import Enum

class Player:

    def __init__(self, class_type="fighter"):
        self.str = 0
        self.dex = 0
        self.con = 0
        self.int = 0
        self.wis = 0
        self.cha = 0
        self.scores = []
        self.class_type = class_type 
    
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
        """Assigns ability scores partially based on quick-build recommendations"""
        #Could I have created classes that inherited from Player for each in-game "class"? Yes.
        #Should I have? Probably.
        temp_scores = self.scores.copy()
        temp_scores.sort()
        
        if self.class_type == "barbarian":
            self.str = temp_scores.pop()
            self.con = temp_scores.pop()
            self.dex = temp_scores.pop()
            self.wis = temp_scores.pop()
            self.cha = temp_scores.pop()
            self.int = temp_scores.pop()
        
        elif self.class_type == "bard":
            self.cha = temp_scores.pop()
            self.dex = temp_scores.pop()
            self.wis = temp_scores.pop()
            self.con = temp_scores.pop()
            self.int = temp_scores.pop()
            self.str = temp_scores.pop()
        
        elif self.class_type == "cleric":
            self.wis = temp_scores.pop()
            self.con = temp_scores.pop()
            self.str = temp_scores.pop()
            self.int = temp_scores.pop()
            self.cha = temp_scores.pop()
            self.dex = temp_scores.pop()
        
        elif self.class_type == "druid":
            self.wis = temp_scores.pop()
            self.con = temp_scores.pop()
            self.int = temp_scores.pop()
            self.cha = temp_scores.pop()
            self.dex = temp_scores.pop()
            self.str = temp_scores.pop()
        
        elif self.class_type == "fighter":
            self.str = temp_scores.pop()
            self.dex = temp_scores.pop()
            self.con = temp_scores.pop()
            self.int = temp_scores.pop()
            self.wis = temp_scores.pop()
            self.cha = temp_scores.pop()
        
        elif self.class_type == "monk":
            self.dex = temp_scores.pop()
            self.wis = temp_scores.pop()
            self.con = temp_scores.pop()
            self.int = temp_scores.pop()
            self.cha = temp_scores.pop()
            self.str = temp_scores.pop()

        elif self.class_type == "paladin":
            self.str = temp_scores.pop()
            self.cha = temp_scores.pop()
            self.con = temp_scores.pop()
            self.wis = temp_scores.pop()
            self.int = temp_scores.pop()
            self.dex = temp_scores.pop()
        
        elif self.class_type == "ranger":
            self.dex = temp_scores.pop()
            self.wis = temp_scores.pop()
            self.con = temp_scores.pop()
            self.str = temp_scores.pop()
            self.cha = temp_scores.pop()
            self.int = temp_scores.pop()
        
        elif self.class_type == "rogue":
            self.dex = temp_scores.pop()
            self.cha = temp_scores.pop()
            self.wis = temp_scores.pop()
            self.int = temp_scores.pop()
            self.con = temp_scores.pop()
            self.str = temp_scores.pop()
        
        elif self.class_type == "sorcerer":
            self.cha = temp_scores.pop()
            self.con = temp_scores.pop()
            self.dex = temp_scores.pop()
            self.wis = temp_scores.pop()
            self.int = temp_scores.pop()
            self.str = temp_scores.pop()
        
        elif self.class_type == "warlock":
            self.cha = temp_scores.pop()
            self.con = temp_scores.pop()
            self.dex = temp_scores.pop()
            self.int = temp_scores.pop()
            self.str = temp_scores.pop()
            self.wis = temp_scores.pop()
        
        elif self.class_type == "wizard":
            self.int = temp_scores.pop()
            self.con = temp_scores.pop()
            self.dex = temp_scores.pop()
            self.cha = temp_scores.pop()
            self.wis = temp_scores.pop()
            self.str = temp_scores.pop()
        
        else:
            raise Exception("Not a valid class type")


