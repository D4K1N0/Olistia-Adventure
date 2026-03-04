#start of code 

def battle(player, enemy):
    while player.health >0 and enemy.health >0:
        print("You are in combat with a Grunt!")
        print(f"This Grunt has {enemy.health}")
        print(f"You adventurer have {player.health}")

        print("Do you want to...")
        print("1. Attack")
        print("2. Run")
        choice = input("Input : ")

        if choice == "1":
            print("You have chosen to attack the Grunt!")
            print("You attack!")

            #dealing damage to the enemy

            enemy.health = enemy.health - player.weapon.attack

            print(f"The enemies health is {enemy.health}\n")

            if enemy.health <=0:
                print("You have defeated the enemy!")
                return True

            #dealing damage to the player from the enemy

            player.health = round(player.health - enemy.attack / player.defence)

            print(f"{player.name}, your health is {player.health}")

            if player.health <=0:
                print("You have been defeated!\n")
                return False

        elif choice == "2":
            print("You have chosen to run away from the Grunt.")
            return False

        else:
            print("Invalid input")