
class Animal:
    def __init__(self, name, species, age):
        self.name = name
        self.species = species
        self.__age = age

    def update_age(self, new_age):
        if new_age >= 0:
            self.__age = new_age
            print("Age updated successfully!")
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
            print("Sound: Roar!")
        elif self.species == "Tiger":
            print("Sound: Growl!")
        else:
            print("Sound: Mammal sound")


class Bird(Animal):
    def __init__(self, name, species, age, can_fly):
        super().__init__(name, species, age)
        self.can_fly = can_fly

    # Overriding parent method
    def make_sound(self):
        if self.species == "Parrot":
            print("Sound: Squawk!")
        elif self.species == "Eagle":
            print("Sound: Screech!")
        else:
            print("Sound: Chirp!")



animal1 = Mammal("Leo", "Lion", 5, True)
animal2 = Mammal("Milo", "Tiger", 4, True)


animal3 = Bird("Polly", "Parrot", 2, True)
animal4 = Bird("Sky", "Penguin", 3, False)



print("----- Mammal Details -----")

print("Name:", animal1.name)
print("Species:", animal1.species)
animal1.display_age()
print("Has Fur:", animal1.has_fur)
animal1.make_sound()

print("\nName:", animal2.name)
print("Species:", animal2.species)
animal2.display_age()
print("Has Fur:", animal2.has_fur)
animal2.make_sound()



print("\n----- Bird Details -----")

print("Name:", animal3.name)
print("Species:", animal3.species)
animal3.display_age()
print("Can Fly:", animal3.can_fly)
animal3.make_sound()

print("\nName:", animal4.name)
print("Species:", animal4.species)
animal4.display_age()
print("Can Fly:", animal4.can_fly)
animal4.make_sound()
