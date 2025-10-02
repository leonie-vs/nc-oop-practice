class Mansion:
    def __init__(self, name, max_ghosts=3):
        self.name = name 
        self.max_ghosts = max_ghosts
        self.ghosts = []

    def add_ghost(self, ghost):
        if len(self.ghosts) < self.max_ghosts:
            return self.ghosts.append(ghost)
        return f'{self.name} is already full!'
    
    def spook_all(self):
        boo_messages = []
        for ghost in self.ghosts:
            ghost_message = ghost.boo()
            boo_messages.append(ghost_message)
        return boo_messages

            

