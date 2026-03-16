# Base Class
class Character:
    def __init__(self, name, health):
        self.name = name
        self.health = health

    def attack(self):
        print(f"{self.name} attacks!")


# Main Character Types
class Warrior(Character):
    def power_attack(self):
        print(f"{self.name} uses power attack!")


class Mage(Character):
    def cast_spell(self):
        print(f"{self.name} casts a magic spell!")


class Archer(Character):
    def long_shot(self):
        print(f"{self.name} shoots from long range!")


# Trait Classes
class Healer:
    def heal(self):
        print("Healing allies...")


class Stealthy:
    def hide(self):
        print("Character is hiding silently")


# Multiple Inheritance
class StealthMage(Mage, Stealthy):
    pass


class HealerWarrior(Warrior, Healer):
    pass


# Object creation
char1 = StealthMage("Shadow Mage", 100)
char2 = HealerWarrior("Holy Warrior", 150)

char1.cast_spell()
char1.hide()

char2.power_attack()
char2.heal()
