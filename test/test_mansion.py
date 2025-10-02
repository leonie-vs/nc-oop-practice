from src.mansion import Mansion
from src.ghost import Ghost

# Test 1
def test_attributes_work_as_intended():
    test_mansion = Mansion("Hearst Castle", 3)
    assert test_mansion.name == "Hearst Castle"
    assert test_mansion.max_ghosts == 3
    assert test_mansion.ghosts == []

# Test 2
def test_add_ghosts_adds_ghost_to_ghosts_list():
    test_mansion = Mansion("Hearst Castle", 3)
    caspar = Ghost("Caspar")
    test_mansion.add_ghost(caspar)
    assert test_mansion.ghosts == [caspar]

# Test 3
def test_add_method_does_not_exceed_max_ghosts():
    test_mansion = Mansion("Hearst Castle", 0)
    caspar = Ghost("Caspar")
    test_mansion.add_ghost(caspar)
    assert test_mansion.ghosts == []

# Test 4
def test_spook_all_returns_boo_message_for_one_ghost():
    test_mansion = Mansion("Hearst Castle", 2)
    caspar = Ghost("Caspar")
    test_mansion.add_ghost(caspar)
    assert test_mansion.spook_all() == ["Boo! I am Caspar and my scariness is 5!"]

 # Test 5   
def test_spook_all_returns_boo_messages_for_multiple_ghosts():
    test_mansion = Mansion("Hearst Castle", 2)
    caspar = Ghost("Caspar")
    poltergeist = Ghost("Poltergeist")
    test_mansion.add_ghost(caspar)
    test_mansion.add_ghost(poltergeist)
    assert test_mansion.spook_all() == ["Boo! I am Caspar and my scariness is 5!", "Boo! I am Poltergeist and my scariness is 5!"]
