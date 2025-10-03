from src.ghost import Ghost
from src.ghost import SneakyGhost
from src.ghost import FriendlyGhost
from src.ghost import BigGhost

# Test 1
def test_attributes_work_as_intended():
    caspar = Ghost("Caspar", scariness=1)
    assert caspar.name == "Caspar"
    assert caspar.scariness == 1
    poltergeist = Ghost("Poltergeist")
    assert poltergeist.scariness == 5

# Test 2
def test_boo_method_returns_correct_string():
    caspar = Ghost("Caspar")
    assert caspar.boo() == "Boo! I am Caspar and my scariness is 5!"
    poltergeist = Ghost("Poltergeist", scariness=15)
    assert poltergeist.boo() == "Boo! I am Poltergeist and my scariness is 15!"

# Test 3
def test_sneaky_ghost_prints_unique_message():
    poltergeist = SneakyGhost("Poltergeist", scariness=15)
    assert poltergeist.boo() == "Boo! I am Poltergeist and I am sneaky! My scariness is 15!"

def test_friendly_ghost_prints_unique_message():
    caspar = FriendlyGhost("Caspar", scariness=0)
    assert caspar.boo() == "Boo! I am friendly Caspar! I will not scare you! My scariness is 0!"

def test_big_ghost_prints_unique_message():
    poltergeist = BigGhost("Poltergeist", scariness=15)
    assert poltergeist.boo() == "Boo! I am Poltergeist and I am huge! My scariness is 15!"

def test_str_method():
    caspar = Ghost("Caspar", scariness=1)
    result = str(caspar)
    assert result == 'Caspar: scariness, 1.'

def test_eq_method():
    caspar = Ghost("Caspar", scariness=1)
    poltergeist = Ghost("Poltergeist", scariness=1)
    result = (caspar == poltergeist)
    assert result == True
    caspar = Ghost("Caspar", scariness=1)
    poltergeist = Ghost("Poltergeist", scariness=15)
    result = (caspar == poltergeist)
    assert result == False

def test_add_method():
    caspar = Ghost("Caspar", scariness=1)
    poltergeist = Ghost("Poltergeist", scariness=5)
    result = caspar + poltergeist
    assert result.name == 'Caspar-Poltergeist'
    assert result.scariness == 6
   