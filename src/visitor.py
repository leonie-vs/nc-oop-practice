class Visitor:
    def __init__(self, name, fear_level=0):
        self.name = name
        self.fear_level = fear_level
        self.current_room = None

    def get_scared(self, amount):
        self.fear_level += amount
        return self.fear_level
    
    def is_terrified(self):
        if self.fear_level > 10:
            return True
        return False
   
    def too_scary(self):
        try:
            self.is_terrified()
        except TooScaryError as e:
            print(('Visitor has fainted due to excessive fear!'))
        
            raise TooScaryError('Visitor has fainted due to excessive fear!')
        
class TooScaryError(Exception):
    def __init__(self, message):
        self.message = message
