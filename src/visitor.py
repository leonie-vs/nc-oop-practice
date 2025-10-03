class Visitor:
    def __init__(self, name, fear_level=0):
        self.name = name
        self.fear_level = fear_level
        self.current_room = None

    def get_scared(self, amount):
        if self.fear_level + amount > 50:
            raise TooScaryError(f'{self.name} has fainted due to excessive fear!')
        self.fear_level += amount
        return self.fear_level
    
    def is_terrified(self):
        if self.fear_level > 50:
            return True
        return False
           
class TooScaryError(Exception):
    pass
