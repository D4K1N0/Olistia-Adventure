#imports

from classes import Mage,Warrior, Tank, Assassin
from weapon import Oldstaff, Oldaxe, Oldswordandshield, Olddaggers
from battle import battle
from enemies import Grunt

#starting text
def startingmenu():
    print("Hello adventurer...")
    print("Are you ready to start your adventure? (y/n)")

    yesorno = input("Ready? : ")

    if yesorno == "y":
        print("\nGood to hear adventurer!")
        print("Now you will pick what class you would like to play during this adventure!\n")

        #stats for classes

        print("--1--")
        staff = Oldstaff()
        character_mage = Mage("Mage", 10, 2, staff)
        print("Classes name: ", character_mage.name)
        print("Classes health: ", character_mage.health)
        print("Classes defense: ", character_mage.defense)
        print()

        print("--2--")
        axe = Oldaxe()
        character_warrior = Warrior("Warrior", 20, 4, axe)
        print("Classes name: ", character_warrior.name)
        print("Classes health: ", character_warrior.health)
        print("Classes defense: ", character_warrior.defense)
        print()

        print("--3--")
        swordandshield = Oldswordandshield()
        character_tank = Tank("Tank", 25, 1, swordandshield)
        print("Classes name: ", character_tank.name)
        print("Classes health: ", character_tank.health)
        print("Classes defense: ", character_tank.defense)
        print()

        print("--4--")
        daggers = Olddaggers()
        character_assassin = Assassin("Assassin", 15, 2, daggers)
        print("Classes name: ", character_assassin.name)
        print("Classes health: ", character_assassin.health)
        print("Classes defense: ", character_assassin.defense)
        print()

        #player's choice of class

        classchoice = input("Make your choice! :")

        if classchoice == "1":
            print("You have chosen to play as a mage!\n")

            print("Now its time to choose your name!")
            charactername = input("name : ")
            player = Mage(charactername, 10, 2, staff)
            return player

        elif classchoice == "2":
            print("You have chosen to play as a warrior!\n")
            
            print("Now its time to choose your name!")
            charactername = input("name : ")
            player = Warrior(charactername, 20, 4, axe)
            return player

        elif classchoice == "3":
            print("You have chosen to play as a tank!\n")
            
            print("Now its time to choose your name!")
            charactername = input("name : ")
            player = Tank(charactername, 25, 1, swordandshield)
            return player

        elif classchoice == "4":
            print("You have chosen to play as a assassin!\n")
            
            print("Now its time to choose your name!")
            charactername = input("name : ")
            player = Assassin(charactername, 15, 2, daggers)
            return player

        else:
            print("Invalid option")
            return None


    else:
        print("\nA shame maybe another time!")

#start of the game

def gameplay(player):
    print(f"Okay {player.name}, get ready to explore\n")
    print("Your adventure starts in a small villege called olistia...")
    print("You have always wanted to go on a quest of your own and you have chosen this day to live out your dream.\n")
    print(player.startingline)
    print()

    #start of gameplay

    print("So {player.name}, where would you like to start your adventure\n")
    print("1. Go to the tavern")
    print("2. Go to the market")

    stage1 = input("Input : ")

    if stage1 == "1":
        print("You have chosen to go to the tarven!\n")
        print("On your way to the tavern you encountered a man hunched over...")
        print("He approaches you can tries to mug you!\n")

        print("What do you do?")
        print("1. Run away from the man")
        print("2. Attack the man")

        option1s1 = input("Input : ")

        if option1s1 == "1":
            print("You have chosen to un away from the man...\n")
            print("You have been engaged in a fight!\n")

            enemy = Grunt()
            battle(player, enemy)

        elif option1s1 == "2":
            print("You have chosen to attack the man...\n")
            print("You have been engaged in a fight!")

            enemy = Grunt()
            battle(player, enemy)

        else:
            print("Invalid input")

    elif stage1 == "2":
        print("You have chosen to go to the market!\n")
        print("On your way to the market you encountered a man hunched over...")
        print("He approaches you can tries to mug you!\n")

        print("What do you do?")
        print("1. Run away from the man")
        print("2. Attack the man")

        option1s1 = input("Input : ")

        if option1s1 == "1":
            print("You have chosen to un away from the man...\n")
            print("You have been engaged in a fight!\n")

            enemy = Grunt()
            battle(player, enemy)

        elif option1s1 == "2":
            print("You have chosen to attack the man...\n")
            print("You have been engaged in a fight!")

            enemy = Grunt()
            battle(player, enemy)

        else:
            print("Invalid input")

    else:
        print("Invalid input")
