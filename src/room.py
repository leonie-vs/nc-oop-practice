class Room:
    def __init__(self, name):
        self.name = name
        self.ghosts = []
        
    def add_ghost(self, ghost):
        self.ghosts.append(ghost)
        return self.ghosts
    
    def __str__(self):
        ghost_names = []
        for ghost in self.ghosts:
            ghost_names.append(ghost.name)
        return self.name + f' contains {ghost_names}.'
    
    def __len__(self):
        return len(self.ghosts)