#classes for weapons

class Weapon:
    def __init__(self, name, attack):
        self.name = name
        self.attack = attack

class Oldstaff(Weapon):
    def __init__(self):
        super().__init__("Old staff", 3)

class Oldaxe(Weapon):
    def __init__(self):
        super().__init__("Old saxe", 4)

class Oldswordandshield(Weapon):
    def __init__(self):
        super().__init__("Old sword and shield", 2)

class Olddaggers(Weapon):
    def __init__(self):
        super().__init__("Old daggers", 3)

