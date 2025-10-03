from src.visitor import Visitor

def test_attributes_work_as_intended():
    leonie = Visitor('Leonie')
    assert leonie.name == 'Leonie'
    assert leonie.fear_level == 0
    izzy = Visitor('Izzy', 5)
    assert izzy.name == 'Izzy'
    assert izzy.fear_level == 5

def test_get_scared_increases_fear_level():
    leonie = Visitor('Leonie')
    leonie.get_scared(5)
    assert leonie.fear_level == 5
    izzy = Visitor('Izzy', 5)
    izzy.get_scared(5)
    assert izzy.fear_level == 10

def test_is_terrified_method():
    leonie = Visitor('Leonie')
    result = leonie.is_terrified()
    assert result == False
    izzy = Visitor('Izzy', 5)
    izzy.get_scared(6)
    result = izzy.is_terrified()
    assert result == True
    jim = Visitor('Jim', 2)
    jim.get_scared(4)
    jim.get_scared(6)
    result = jim.is_terrified()
    assert result == True

