import random


class Hero:
    def __init__(self, name, level, health, strength):
        self.name = name
        self.level = level
        self.health = health
        self.strength = strength

    def greet(self):
        print(f"Привет! Я {self.name}")

    def attack(self):
        print(f"{self.name} наносит удар!")

    def rest(self):
        self.health += 10
        print(f"{self.name} отдыхает. Здоровье: {self.health}")


class Warrior(Hero):
    def __init__(self, name, level, health, strength, stamina):
        super().__init__(name, level, health, strength)
        self.stamina = stamina

    def attack(self):
        print("Воин атакует мечом!")


class Mage(Hero):
    def __init__(self, name, level, health, strength, mana):
        super().__init__(name, level, health, strength)
        self.mana = mana

    def attack(self):
        print("Маг гатовит заклинание!")


class Assassin(Hero):
    def __init__(self, name, level, health, strength, stealth):
        super().__init__(name, level, health, strength)
        self.stealth = stealth

    def attack(self):
        print("Ассасин атакует из тени !")


warrior = Warrior("Warrior", 5, 100, 20, 80)
mage = Mage("Mage", 5, 80, 30, 100)
assassin = Assassin("Assassin", 5, 90, 25, 70)

heroes = [warrior, mage, assassin]

print("===== КАМЕНЬ, НОЖНИЦЫ, БУМАГА =====")
print("Выберите героя: Warrior / Mage / Assassin")

choice = input("Ваш выбор: ").lower()

if choice == "warrior":
    player = warrior
elif choice == "mage":
    player = mage
elif choice == "assassin":
    player = assassin
else:
    print("Неправильный выбор!")
    exit()

opponent = random.choice([hero for hero in heroes if hero != player])

print("\nВы выбрали:", player.name)
print("Противник:", opponent.name)

print("\nНачинается бой!")

player.attack()
opponent.attack()

if player == warrior and opponent == assassin:
    winner = player
elif player == assassin and opponent == mage:
    winner = player
elif player == mage and opponent == warrior:
    winner = player
else:
    winner = opponent

print("\nПобедитель:", winner.name)