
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
            print("Invalid age! Age cannot be negative.")

    
    def display_age(self):
        print("Age:", self.__age)