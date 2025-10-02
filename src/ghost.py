class Ghost:
    def __init__(self, name, scariness=5):
        self.name = name
        self.scariness = scariness
    
    def boo(self):
        return f'Boo! I am {self.name} and my scariness is {self.scariness}!'