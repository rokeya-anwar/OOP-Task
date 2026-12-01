
from abc import ABC, abstractmethod


# Abstract Parent Class
class Staff(ABC):

    @abstractmethod
    def perform_duties(self):
        pass

    @abstractmethod
    def attend_meeting(self):
        pass


# Child Class 1
class Zookeeper(Staff):

    def perform_duties(self):
        print("Zookeeper: Feeding animals and cleaning their habitats.")

    def attend_meeting(self):
        print("Zookeeper: Attending the daily staff meeting.")


# Child Class 2
class Veterinarian(Staff):

    def perform_duties(self):
        print("Veterinarian: Checking animal health and providing treatment.")

    def attend_meeting(self):
        print("Veterinarian: Attending the veterinary team meeting.")


# Creating objects
zookeeper = Zookeeper()
veterinarian = Veterinarian()


# Calling methods
print("----- Zookeeper Duties -----")
zookeeper.perform_duties()
zookeeper.attend_meeting()

print("\n----- Veterinarian Duties -----")
veterinarian.perform_duties()
veterinarian.attend_meeting()
