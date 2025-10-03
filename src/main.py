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

leonie = Visitor('Leonie', 48)
izzy = Visitor('Izzy')
test_mansion = Mansion("Hearst Castle", 3)
kitchen = Room('kitchen')
bedroom = Room('bedroom')
poltergeist = BigGhost("Poltergeist", scariness=6)
beetlejuice = SneakyGhost("Beetlejuice", scariness=3)
caspar = Ghost("Caspar", scariness= 2)
kitchen.add_ghost(poltergeist)
kitchen.add_ghost(beetlejuice)
bedroom.add_ghost(caspar)
test_mansion.add_room(kitchen)
test_mansion.add_room(bedroom)
test_mansion.tour(leonie)
test_mansion.tour(izzy)
leonie.fear_level == 48
