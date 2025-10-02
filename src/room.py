class Room:
    def __init__(self, name):
        self.name = name
        self.ghosts = []
        
    def add_ghost(self, ghost):
        self.ghosts.append(ghost)
        return self.ghosts