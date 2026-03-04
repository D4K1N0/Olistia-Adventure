#imports

from gameplay import startingmenu
from gameplay import gameplay

if __name__ == "__main__":
    player = startingmenu()
    if player is not None:
        gameplay(player)
