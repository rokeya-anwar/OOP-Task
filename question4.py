
class Animal:
    def __init__(self, name, species, age):
        self.name = name
        self.species = species
        self.__age = age

    def update_age(self, new_age):
        if new_age >= 0:
            self.__age = new_age
        else:
            print("Age cannot be negative.")

    def display_age(self):
        print("Age:", self.__age)

    def make_sound(self):
        print("Some animal sound")



class Mammal(Animal):
    def __init__(self, name, species, age, has_fur):
        super().__init__(name, species, age)
        self.has_fur = has_fur

    def make_sound(self):
        if self.species == "Lion":
            print("Roar!")
        elif self.species == "Tiger":
            print("Growl!")
        else:
            print("Mammal sound")

class Bird(Animal):
    def __init__(self, name, species, age, can_fly):
        super().__init__(name, species, age)
        self.can_fly = can_fly

    def make_sound(self):
        if self.species == "Parrot":
            print("Squawk!")
        elif self.species == "Eagle":
            print("Screech!")
        else:
            print("Chirp!")



def animal_sound(animal):
    print(animal.name, "makes this sound:")
    animal.make_sound()



lion = Mammal("Leo", "Lion", 5, True)
tiger = Mammal("Milo", "Tiger", 4, True)

parrot = Bird("Polly", "Parrot", 2, True)
eagle = Bird("Sky", "Eagle", 3, True)



animal_sound(lion)
animal_sound(tiger)
animal_sound(parrot)
animal_sound(eagle)
