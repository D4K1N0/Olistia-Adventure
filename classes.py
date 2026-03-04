#classes for character

class Character:
    def __init__(self, name, health, defense, weapon):
        self.name = name
        self.health = health
        self.defense = defense
        self.weapon = weapon

class Mage(Character):
    startingline = ("You pick up the old staff from the attic...\nNow the world doesn't seem so big!")

class Warrior(Character):
    startingline = ("You pick up the old battle axe from the attic...\nNow the world doesn't seem so big!")

class Tank(Character):
    startingline = ("You pick up the old sword and shield from the attic...\nNow the world doesn't seem so big!")

class Assassin(Character):
    startingline = ("You pick up the old pair of daggers from the attic...\nNow the world doesn't seem so big!")
