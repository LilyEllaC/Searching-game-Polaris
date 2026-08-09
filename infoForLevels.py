import random
import sprites
import constants as const

class Game():
    def __init__(self):
        self.globalX=0
        self.minX=-1200
        self.maxX=0
        self.player=sprites.Player(self.minX, self.maxX)
        self.background=sprites.Background(self.globalX, self.minX)

        #rocks
        self.numRocks=random.randint(3,10)
        self.rocks=[]
        self.redRockNum=0
        for i in range(self.numRocks):
            if random.randint(0,10)>=7:
                image="assets/redRock.png"
                self.redRockNum+=1
            else: 
                image="assets/rock.png"
            self.rocks.append(sprites.Rocks(self.globalX, random.randint(200, 800), random.randint(100, const.WIDTH-200), image))
            if self.player.rect.colliderect(self.rocks[i].rect):
                self.rocks[i].x, self.rocks[i].y=random.randint(200, 800), random.randint(100, const.WIDTH-200)
                self.rocks[i].rect.x, self.rocks[i].rect.y=self.rocks[i].x, self.rocks[i].y
            #looping so it works
            while self.player.rect.colliderect(self.rocks[i].rect):
                print("Fixing")
                self.rocks[i].x, self.rocks[i].y=random.randint(200, 800), random.randint(100, const.WIDTH-200)
                self.rocks[i].rect.x, self.rocks[i].rect.y=self.rocks[i].x, self.rocks[i].y

                        
        #other ducks
        hasPineapple=[False, False, False, False, False]
        duckWithPineapple=random.randint(0,4)
        hasPineapple[duckWithPineapple]=True
        duckColours=["RED", "ORANGE", "GREEN", "BLUE", "PURPLE"]
        questions=[("How many of the rocks are red?", " "+str(self.redRockNum)), ("What colour is the that stole the pineapple?"," "+duckColours[duckWithPineapple]), ("How many stickfigures are hidden in the grass?", " 7"), ("How many rocks are there?", " "+str(self.numRocks)), ("last question", " 10")]
        self.ducks=[]
        self.geese=[]
        
        for i in range(5):
            self.ducks.append(sprites.Ducks(self.globalX, random.randint(self.maxX+30, self.minX*-1+const.WIDTH-130), random.randint(30, const.HEIGHT-130), questions[i][0], i, questions[i][1], hasPineapple[i]))
            self.geese.append(sprites.Geese(random.randint(self.maxX+30, self.minX*-1+const.WIDTH-130), random.randint(30, const.HEIGHT-130)))
        self.finishedDucks=[]

        
        #for the scenes
        self.sceneNum=0  
        self.timer=0
        self.ducksArrived=[]



#creating the stuff 
gameStuff=Game()
