from src.ghost import Ghost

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


