
class Avenger:

    def __init__(self, name, age, gender, super_power, weapon, leader=False):

        self.name = name
        self.age = age
        self.gender = gender
        self.super_power = super_power
        self.weapon = weapon
        self.leader = leader

    def get_information(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("Gender:", self.gender)
        print("Super Power:", self.super_power)
        print("Weapon:", self.weapon)

    def is_leader(self):
        if self.leader:
            print(self.name, "is the Leader of the Avengers.")
        else:
            print(self.name, "is not the Leader of the Avengers.")

captain_america = Avenger("Captain America",105,"Male","Super Strength","Shield",True)
iron_man = Avenger("Iron Man",48,"Male","Technology","Armor")
black_widow = Avenger("Black Widow",35,"Female","Superhuman","Batons")
hulk = Avenger("Hulk",49,"Male","Unlimited Strength","No Weapon")
thor = Avenger("Thor",1500,"Male","Super Energy","Mjolnir")
hawkeye = Avenger("Hawkeye",41,"Male","Fighting Skills", "Bow and Arrows")
avengers = [captain_america,iron_man,black_widow,hulk,thor,hawkeye]

for hero in avengers:
    hero.get_information()
    hero.is_leader()