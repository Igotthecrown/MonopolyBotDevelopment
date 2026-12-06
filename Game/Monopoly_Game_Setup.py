class Game:

    def __init__(self,players,board):
        self.player1,self.player2 = players
        self.board = board


class Tile:
    
    def __init__(self,type,name):
        self.type = type
        self.name = name
        #infos about a tile
