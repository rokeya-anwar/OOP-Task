class Animal:
    def __init__(self, name, species, age, sound):
        self.name = name
        self.species = species
        self.age = age
        self.sound = sound

    def make_sound(self):
        print(self.sound)


animal1 = Animal("Leo", "Lion", 5, "Roar!")
animal2 = Animal("Milo", "Tiger", 4, "Growl!")
animal3 = Animal("Daisy", "Elephant", 10, "Trumpet!")

animal1.make_sound()
animal2.make_sound()
animal3.make_sound()
