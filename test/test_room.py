from src.room import Room
from src.ghost import Ghost

def test_add_ghost_methos_adds_ghost_to_room():
    kitchen = Room('Kitchen')
    caspar = Ghost("Caspar", scariness=1)
    kitchen.add_ghost(caspar)
    assert kitchen.ghosts == [caspar]