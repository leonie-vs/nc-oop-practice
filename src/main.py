from ghost import Ghost
from mansion import Mansion
from visitor import Visitor
from src.room import Room
from src.ghost import SneakyGhost
from src.ghost import FriendlyGhost
from src.ghost import BigGhost

kitchen = Room('Kitchen')
caspar = Ghost("Caspar", scariness=1)
kitchen.add_ghost(caspar)
print(kitchen)
print(len(kitchen))

caspar = Ghost("Caspar", scariness=1)
poltergeist = Ghost("Poltergeist", scariness=15)
print(caspar == poltergeist)
