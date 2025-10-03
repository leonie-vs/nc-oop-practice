class Mansion:
    def __init__(self, name, max_ghosts=3):
        self.name = name 
        self.max_ghosts = max_ghosts
        self.rooms = []

    def add_room(self, room):
        ghosts_in_mansion = 0
        for room_in_mansion in self.rooms:
            ghosts_in_mansion += len(room_in_mansion.ghosts)
        
        if ghosts_in_mansion + len(room.ghosts) <= self.max_ghosts:    
            print(self.rooms.append(room))
        return self.rooms

    def list_rooms(self):
        list_rooms = []
        for room_in_mansion in self.rooms:
            list_rooms.append(room_in_mansion)
        return list_rooms
    
    # def add_ghost(self, room, ghost):
    #     list_ghosts = []
    #     ghosts_in_mansion = 0
    #     for room_in_mansion in self.rooms:
    #         ghosts_in_mansion += len(room_in_mansion.ghosts)
    #         if ghosts_in_mansion < self.max_ghosts:
    #             return list_ghosts.append(ghost)
    #         return f'{self.name} is already full!'
    
    def spook_all(self):
        boo_messages = []
        for room in self.rooms:
            for ghost in room.ghosts:
                ghost_message = ghost.boo()
                boo_messages.append(ghost_message)
        return boo_messages
    
    def scare_visitor(self, visitor, room):    
        for ghost in room.ghosts:

            visitor.fear_level += ghost.scariness
            #print(f'{ghost.name} scared {visitor.name}, for {ghost.scariness} fear points. {visitor.name}\'s new fear level is {visitor.fear_level}.')
        return visitor.fear_level
    
    def move_visitor(self, visitor, room):
        visitor.current_room = room
        return self.scare_visitor(visitor, visitor.current_room)
    
    def tour(self, visitor):
        room_statements =[]
        for room_in_mansion in self.rooms:
            self.move_visitor(visitor, room_in_mansion)
        
            ghost_names = [ghost.name for ghost in room_in_mansion.ghosts]
            
            room_statements.append(f'{visitor.name} has entered {room_in_mansion.name}. {ghost_names} have scared them. {visitor.name}\'s fear level is now {visitor.fear_level}.')
        print(room_statements)
        return room_statements
    
    def __len__(self):
        return len(self.rooms)

    def __str__(self):
        statements = [str(room) for room in self.rooms]
        return ' '.join(statements)
