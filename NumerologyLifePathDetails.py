#Name:Yamama shikh othman
# Reflection:
# Liked: Adding features using inheritance.
# Struggled: Property syntax 
# Decoration: make methods act like variables.
# 2 Things Learned:
# 1. Inheritance from parent classes.
# 2. Dictionaries instead of if-elif.
from Numerology import Numerology

class NumerologyLifePathDetails(Numerology):
    def __init__(self, Name, Birthdate):
        super().__init__(Name, Birthdate)

    @property
    def Name(self):
        return self.getName()

    @property
    def Birthdate(self):
        return self.getBirthdate()

    @property
    def Attitude(self):
        return self.getAttitude()

    @property
    def BirthDay(self):
        return self.getBirthDay()

    @property
    def LifePath(self):
        return self.getLifePath()

    @property
    def Personality(self):
        return self.getPersonality()

    @property
    def PowerName(self):
        return self.getPowerName()

    @property
    def Soul(self):
        return self.getSoul()

    @property
    def LifePathDescription(self):
        info = {
            1: "The Independent: Wants to work/think for themselves",
            2: "The Mediator: Avoids conflict and wants love and harmony",
            3: "The Performer: Likes music, art and to perform or get attention",
            4: "The Teacher Truth Seeker: Is meant to be a teacher or mentor and is truthful",
            5: "The Adventurer: Likes to travel and meet others, often a extrovert",
            6: "The Inner Child: Is meant to be a parent and/or one that is young at heart",
            7: "The Naturalist: Enjoy nature and water and alternative life paths, open to spirituality",
            8: "The Executive: Gravitates to money and power",
            9: "The Humanitarian: Helps others and/or experiences pain and learns the hard way"
        }
        
        number = self.LifePath
        return info.get(number)
