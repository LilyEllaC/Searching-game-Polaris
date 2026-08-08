import random
import sprites
import constants as const

class Game():
    def __init__(self):
        self.globalX=0
        self.minX=-1000
        self.maxX=0
        self.player=sprites.Player(self.minX, self.maxX)
        self.background=sprites.Background(self.globalX)

        #other ducks
        questions=["How many of the rocks are red?", "What colour is george?", "Another question", "fourth question", "last question"]
        self.ducks=[]
        self.geese=[]
        for i in range(4):
            self.ducks.append(sprites.Ducks(self.globalX, random.randint(self.maxX+30, self.minX*-1+const.WIDTH-130), random.randint(30, const.HEIGHT-130), questions[i], i))
            self.geese.append(sprites.Geese(random.randint(self.maxX+30, self.minX*-1+const.WIDTH-130), random.randint(30, const.HEIGHT-130)))

        #rocks
        self.numRocks=random.randint(3,10)
        self.rocks=[]
        for i in range(self.numRocks):
            self.rocks.append(sprites.Rocks(self.globalX, random.randint(200, 800), random.randint(100, const.WIDTH-200)))



#creating the stuff 
gameStuff=Game()
