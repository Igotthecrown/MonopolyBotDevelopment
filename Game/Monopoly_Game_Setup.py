class Game:
    color_monoply = {} #will add the things here later.
    def __init__(self,players,board):
        self.player1,self.player2 = players
        self.board = board

class Tile:
    def __init__(self,type,name):
        self.type = type
        self.name = name
        #infos about a tile
class Property(Tile):
    def __init__(self,name,price,rent,color):
        super().__init__("Property",name)
        self.price = price
        self.rent = rent
        self.color = color
        self.owner = None
