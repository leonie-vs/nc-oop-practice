from src.room import Room
from src.ghost import Ghost

def test_add_ghost_methos_adds_ghost_to_room():
    kitchen = Room('Kitchen')
    caspar = Ghost("Caspar", scariness=1)
    kitchen.add_ghost(caspar)
    assert kitchen.ghosts == [caspar]

def test__str__changes_print():
    kitchen = Room('Kitchen')
    caspar = Ghost("Caspar", scariness=1)
    kitchen.add_ghost(caspar)
    result = str(kitchen)
    assert result == 'Kitchen contains [\'Caspar\'].'

def test__len__changes_length():
    kitchen = Room('Kitchen')
    caspar = Ghost("Caspar", scariness=1)
    kitchen.add_ghost(caspar)
    result = len(kitchen)
    assert result == 1
    kitchen = Room('Kitchen')
    caspar = Ghost("Caspar", scariness=1)
    poltergeist = Ghost("Poltergeist")
    kitchen.add_ghost(caspar)
    kitchen.add_ghost(poltergeist)
    result = len(kitchen)
    assert result == 2