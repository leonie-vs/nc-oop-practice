from src.mansion import Mansion
from src.ghost import Ghost
from src.visitor import Visitor
from src.ghost import SneakyGhost
from src.ghost import FriendlyGhost
from src.ghost import BigGhost
from src.room import Room
from src.visitor import TooScaryError
import pytest

# Test 1
def test_attributes_work_as_intended():
    test_mansion = Mansion("Hearst Castle", 3)
    assert test_mansion.name == "Hearst Castle"
    assert test_mansion.max_ghosts == 3
    assert test_mansion.rooms == []

# Test 2
def test_add_room_adds_room_to_room_list():
    test_mansion = Mansion("Hearst Castle", 3)
    kitchen = Room('Kitchen')
    test_mansion.add_room(kitchen)
    assert test_mansion.rooms == [kitchen]

# Test 3
def test_add_rooms_method_adds_room_if_max_ghosts_not_exceeded():
    test_mansion = Mansion("Hearst Castle", 1)
    kitchen = Room('Kitchen')
    caspar = Ghost("Caspar")
    kitchen.add_ghost(caspar)
    result = test_mansion.add_room(kitchen)
    assert result == [kitchen]

def test_add_rooms_method__doesnt_add_room_if_max_ghosts_is_exceeded():
    test_mansion = Mansion("Hearst Castle", 0)
    kitchen = Room('Kitchen')
    caspar = Ghost("Caspar")
    kitchen.add_ghost(caspar)
    result = test_mansion.add_room(kitchen)
    assert result == []

def test_add_rooms_method__doesnt_add_room_if_max_ghosts_is_exceeded_2():
    test_mansion = Mansion("Hearst Castle", 1)
    kitchen = Room('Kitchen')
    caspar = Ghost("Caspar")
    kitchen.add_ghost(caspar)
    test_mansion.add_room(kitchen)
    bedroom = Room('Bedroom')
    poltergeist = Ghost("Poltergeist")
    bedroom.add_ghost(poltergeist)
    result = test_mansion.add_room(bedroom)
    assert result == [kitchen]

def test_add_rooms_method__doesnt_add_room_if_max_ghosts_is_exceeded_3():
    test_mansion = Mansion("Hearst Castle", 2)
    kitchen = Room('Kitchen')
    caspar = Ghost("Caspar")
    kitchen.add_ghost(caspar)
    test_mansion.add_room(kitchen)
    bedroom = Room('Bedroom')
    poltergeist = Ghost("Poltergeist")
    poltergeist2 = Ghost("Poltergeist2")
    bedroom.add_ghost(poltergeist)
    bedroom.add_ghost(poltergeist2)
    result = test_mansion.add_room(bedroom)
    print(result)
    assert result == [kitchen]

# Test 4
def test_spook_all_returns_boo_message_for_one_ghost():
    test_mansion = Mansion("Hearst Castle", 2)
    kitchen = Room('Kitchen')
    caspar = Ghost("Caspar")
    kitchen.add_ghost(caspar)
    test_mansion.add_room(kitchen)
    assert test_mansion.spook_all() == ["Boo! I am Caspar and my scariness is 5!"]

#  Test 5   
def test_spook_all_returns_boo_messages_for_multiple_ghosts():
    test_mansion = Mansion("Hearst Castle", 2)
    caspar = Ghost("Caspar")
    kitchen = Room('Kitchen')
    poltergeist = Ghost("Poltergeist")
    kitchen.add_ghost(caspar)
    kitchen.add_ghost(poltergeist)
    test_mansion.add_room(kitchen)
    assert test_mansion.spook_all() == ["Boo! I am Caspar and my scariness is 5!", "Boo! I am Poltergeist and my scariness is 5!"]

def test_scare_visitor_increases_fear_level_for_one_ghost():
    test_mansion = Mansion("Hearst Castle", 2)
    caspar = Ghost("Caspar", scariness= 2)
    leonie = Visitor("Leonie")
    kitchen = Room('Kitchen')
    kitchen.add_ghost(caspar)
    test_mansion.add_room(kitchen)
    test_mansion.move_visitor(leonie, kitchen)
    assert leonie.fear_level == 2

def test_scare_visitor_increases_fear_level_for_multiple_ghost():
    test_mansion = Mansion("Hearst Castle", 2)
    caspar = Ghost("Caspar", scariness= 2)
    poltergeist = Ghost("Poltergeist", scariness=10)
    leonie = Visitor("Leonie")
    kitchen = Room('Kitchen')
    kitchen.add_ghost(caspar)
    kitchen.add_ghost(poltergeist)
    test_mansion.add_room(kitchen)
    test_mansion.move_visitor(leonie, kitchen)
    assert leonie.fear_level == 12

def test_scare_visitor_increases_fear_level_for_multiple_ghosts_and_multiple_rooms():
    test_mansion = Mansion("Hearst Castle", 3)
    caspar = Ghost("Caspar", scariness= 2)
    poltergeist = Ghost("Poltergeist", scariness=10)
    leonie = Visitor("Leonie")
    kitchen = Room('Kitchen')
    kitchen.add_ghost(caspar)
    kitchen.add_ghost(poltergeist)
    test_mansion.add_room(kitchen)
    bedroom= Room('Bedroom')
    beetlejuice = SneakyGhost("Beetlejuice", scariness=3)
    bedroom.add_ghost(beetlejuice)
    test_mansion.add_room(bedroom)
    test_mansion.move_visitor(leonie, kitchen)
    test_mansion.move_visitor(leonie, bedroom)
    assert leonie.fear_level == 15

def test_scare_visitor_increases_fear_level_for_different_ghost_types():
    test_mansion = Mansion("Hearst Castle", 3)
    caspar = FriendlyGhost("Caspar", scariness=0)
    poltergeist = BigGhost("Poltergeist", scariness=7)
    beetlejuice = SneakyGhost("Beetlejuice", scariness=3)
    leonie = Visitor("Leonie")
    kitchen = Room('Kitchen')
    kitchen.add_ghost(caspar)
    kitchen.add_ghost(poltergeist)
    bedroom= Room('Bedroom')
    bedroom.add_ghost(beetlejuice)
    test_mansion.add_room(kitchen)
    test_mansion.add_room(bedroom)
    test_mansion.move_visitor(leonie, kitchen)
    test_mansion.move_visitor(leonie, bedroom)
    assert leonie.fear_level == 10

def test_move_visitor():
    leonie = Visitor('Leonie')
    test_mansion = Mansion("Hearst Castle", 3)
    kitchen = Room('kitchen')
    test_mansion.add_room(kitchen)
    test_mansion.move_visitor(leonie, kitchen)
    assert leonie.current_room == kitchen

def test_move_visitor_through_multiple_rooms():
    leonie = Visitor('Leonie')
    test_mansion = Mansion("Hearst Castle", 3)
    kitchen = Room('kitchen')
    bedroom = Room('bedroom')
    test_mansion.add_room(kitchen)
    test_mansion.add_room(bedroom)
    test_mansion.move_visitor(leonie, kitchen)
    assert leonie.current_room == kitchen
    test_mansion.move_visitor(leonie, bedroom)
    assert leonie.current_room == bedroom

def test_tour_returns_correct_statement():
    leonie = Visitor('Leonie')
    test_mansion = Mansion("Hearst Castle", 3)
    kitchen = Room('kitchen')
    poltergeist = BigGhost("Poltergeist", scariness=7)
    beetlejuice = SneakyGhost("Beetlejuice", scariness=3)
    kitchen.add_ghost(poltergeist)
    kitchen.add_ghost(beetlejuice)
    test_mansion.add_room(kitchen)
    result = test_mansion.tour(leonie)
    assert result == ["Leonie has entered kitchen. ['Poltergeist', 'Beetlejuice'] have scared them. Leonie's fear level is now 10."]

def test_tour_returns_correct_statement_for_multiple_rooms():
    leonie = Visitor('Leonie')
    test_mansion = Mansion("Hearst Castle", 3)
    kitchen = Room('kitchen')
    bedroom = Room('bedroom')
    poltergeist = BigGhost("Poltergeist", scariness=7)
    beetlejuice = SneakyGhost("Beetlejuice", scariness=3)
    caspar = Ghost("Caspar", scariness= 2)
    kitchen.add_ghost(poltergeist)
    kitchen.add_ghost(beetlejuice)
    bedroom.add_ghost(caspar)
    test_mansion.add_room(kitchen)
    test_mansion.add_room(bedroom)
    result = test_mansion.tour(leonie)
    assert result == ["Leonie has entered kitchen. ['Poltergeist', 'Beetlejuice'] have scared them. Leonie's fear level is now 10.", 
                      "Leonie has entered bedroom. ['Caspar'] have scared them. Leonie's fear level is now 12."]

def test_len_method():
    test_mansion = Mansion("Hearst Castle", 3)
    kitchen = Room('kitchen')
    bedroom = Room('bedroom')
    test_mansion.rooms = [kitchen, bedroom]
    result = len(test_mansion)
    assert result == 2

def test_str_method():
    test_mansion = Mansion("Hearst Castle", 3)
    kitchen = Room('kitchen')
    bedroom = Room('bedroom')
    poltergeist = BigGhost("Poltergeist", scariness=7)
    beetlejuice = SneakyGhost("Beetlejuice", scariness=3)
    caspar = Ghost("Caspar", scariness= 2)
    kitchen.add_ghost(poltergeist)
    kitchen.add_ghost(beetlejuice)
    bedroom.add_ghost(caspar)
    test_mansion.add_room(kitchen)
    test_mansion.add_room(bedroom)
    result = str(test_mansion)
    print(result)
    assert result == 'kitchen contains [\'Poltergeist\', \'Beetlejuice\']. bedroom contains [\'Caspar\'].'

def test_excpetion_too_scary():
    leonie = Visitor('Leonie', 48)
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
    result = test_mansion.tour(leonie)
    assert "Leonie has fainted due to excessive fear!" in result
    
def test_exception_handled_without_stopping_code():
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
    assert test_mansion.tour(leonie) == ['Leonie has fainted due to excessive fear!']
    test_mansion.tour(izzy)
    assert leonie.fear_level == 48