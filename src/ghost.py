class Ghost:
    def __init__(self, name, scariness=5):
        self.name = name
        self.scariness = scariness
    
    def boo(self):
        return f'Boo! I am {self.name} and my scariness is {self.scariness}!'
    
    def __str__(self):
        return self.name + f': scariness, {self.scariness}.'
    
    def __eq__(self, other):
        if self.scariness == other.scariness:
            return True
        return False
    
    def __add__(self, other):
        name = self.name + '-' + other.name
        scariness = self.scariness + other.scariness
        new_ghost = Ghost(name, scariness)
        return new_ghost

    
class SneakyGhost(Ghost):
    def boo(self):
         return f'Boo! I am {self.name} and I am sneaky! My scariness is {self.scariness}!'

class FriendlyGhost(Ghost):
    def boo(self):
         return f'Boo! I am friendly {self.name}! I will not scare you! My scariness is {self.scariness}!'

class BigGhost(Ghost):
    def boo(self):
         return f'Boo! I am {self.name} and I am huge! My scariness is {self.scariness}!'

