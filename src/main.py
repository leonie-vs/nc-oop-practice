from ghost import Ghost
from mansion import Mansion
from visitor import Visitor
from src.room import Room
from src.ghost import SneakyGhost
from src.ghost import FriendlyGhost
from src.ghost import BigGhost

test_mansion = Mansion("Hearst Castle", 5)
kitchen = Room('Kitchen')
bathroom = Room('Bathroom')
bedroom = Room('Bedroom')
test_mansion.add_room(kitchen)
test_mansion.add_room(bathroom)
test_mansion.add_room(bedroom)
print(test_mansion.list_rooms())

caspar = FriendlyGhost("Caspar", scariness=0)
poltergeist = BigGhost("Poltergeist", scariness=7)
beetlejuice = SneakyGhost("Beetlejuice", scariness=3)
bathroom.add_ghost(beetlejuice)
bedroom.add_ghost(caspar)
bedroom.add_ghost(poltergeist)
print(kitchen.ghosts)
print(bedroom.ghosts)
print(bathroom.ghosts)

leonie = Visitor("Leonie")

print(test_mansion.scare_visitor(leonie))
print(test_mansion.spook_all())