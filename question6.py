
from abc import ABC, abstractmethod


# ==================================
# 1. ANIMAL PARENT CLASS
# ==================================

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
        return self.__age

    def make_sound(self):
        print("Some animal sound")


# ==================================
# 2. MAMMAL CHILD CLASS
# ==================================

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


# ==================================
# 3. BIRD CHILD CLASS
# ==================================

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


# ==================================
# 4. ABSTRACT STAFF CLASS
# ==================================

class Staff(ABC):

    def __init__(self, name):
        self.name = name

    @abstractmethod
    def perform_duties(self):
        pass

    @abstractmethod
    def attend_meeting(self):
        pass


# ==================================
# 5. ZOOKEEPER CHILD CLASS
# ==================================

class Zookeeper(Staff):

    def perform_duties(self):
        print("Feeding animals and cleaning habitats.")

    def attend_meeting(self):
        print("Attending daily zoo staff meeting.")


# ==================================
# 6. VETERINARIAN CHILD CLASS
# ==================================

class Veterinarian(Staff):

    def perform_duties(self):
        print("Checking animal health and providing treatment.")

    def attend_meeting(self):
        print("Attending veterinary team meeting.")


# ==================================
# 7. ZOO CLASS
# ==================================

class Zoo:

    def __init__(self, name):
        self.name = name
        self.animals = []
        self.staff = []

    # Add animals
    def add_animal(self, animal):
        self.animals.append(animal)
        print(animal.name, "added to the zoo.")

    # Add staff
    def add_staff(self, staff_member):
        self.staff.append(staff_member)
        print(staff_member.name, "added to the zoo staff.")

    # Display animal information
    def list_animals(self):
        print("\n========== ZOO ANIMALS ==========")

        for animal in self.animals:
            print("\nName:", animal.name)
            print("Species:", animal.species)
            print("Age:", animal.display_age())

            if isinstance(animal, Mammal):
                print("Has Fur:", animal.has_fur)

            elif isinstance(animal, Bird):
                print("Can Fly:", animal.can_fly)

            print("Sound:")
            animal.make_sound()

    # Display staff information
    def list_staff(self):
        print("\n========== ZOO STAFF ==========")

        for staff_member in self.staff:
            print("\nName:", staff_member.name)
            print("Position:", type(staff_member).__name__)

            print("Duties:")
            staff_member.perform_duties()

            print("Meeting:")
            staff_member.attend_meeting()


# ==================================
# 8. CREATING ZOO OBJECT
# ==================================

my_zoo = Zoo("National Zoo")


# ==================================
# 9. CREATING ANIMAL OBJECTS
# ==================================

lion = Mammal("Leo", "Lion", 5, True)
tiger = Mammal("Milo", "Tiger", 4, True)

parrot = Bird("Polly", "Parrot", 2, True)
eagle = Bird("Sky", "Eagle", 3, True)


# ==================================
# 10. CREATING STAFF OBJECTS
# ==================================

keeper = Zookeeper("John")
vet = Veterinarian("David")


# ==================================
# 11. ADDING ANIMALS AND STAFF
# ==================================

my_zoo.add_animal(lion)
my_zoo.add_animal(tiger)
my_zoo.add_animal(parrot)
my_zoo.add_animal(eagle)

my_zoo.add_staff(keeper)
my_zoo.add_staff(vet)


# ==================================
# 12. DISPLAYING ZOO INFORMATION
# ==================================

my_zoo.list_animals()
my_zoo.list_staff()
