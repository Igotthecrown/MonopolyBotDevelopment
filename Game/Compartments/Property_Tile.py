class Property_Tile:
    def __init__(self,name,price,rents,mortage_cost,house_cost,hotel_cost,color):
        self.built = {'houses':0,'hotels':0}
        self.name = name
        self.price = price
        self.rents = rents
        self.mortage_cost = mortage_cost
        self.mortaged = False
        '''
        mortage * 1.1 to pay back
        '''
        self.house_cost = house_cost
        self.hotel_cost = hotel_cost
        self.color = color
        self.owner = None
MEDITERRANEAN_AVENEUE = Property_Tile("Mediterranean Avenue", 60, [2,4,10,30,90,160,250], 30, 50, 50, "brown")
BALTIC_AVENUE = Property_Tile("Baltic Avenue", 60, [4,8,20,60,180,320,450], 30, 50, 50, "brown")
RHODE_ISLAND_AVENUE = Property_Tile("Rhode Island Avenue", 100, [6,12,30,90,270,400,550], 50, 50, 50, "light blue")
VERMONT_AVENUE = Property_Tile("Vermont Avenue", 100, [6,12,30,90,270,400,550], 50, 50, 50, "light blue")
CONNECTICUT_AVENUE = Property_Tile("Connecticut Avenue", 120, [8,16,40,100,300,450,600], 60, 50, 50, "light blue")