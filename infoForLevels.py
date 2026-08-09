import random
import pygame
import sprites
import constants as const

class Game():
    def __init__(self):
        self.globalX=0
        self.minX=-1200
        self.maxX=0
        self.player=sprites.Player(self.minX, self.maxX)
        self.background=sprites.Background(self.globalX, self.minX)
        self.gameTimer=0
        self.highScore=False

        #rocks
        self.numRocks=random.randint(5,12)
        self.rocks=[]
        self.redRockNum=0
        for i in range(self.numRocks):
            if random.randint(0,10)>=7:
                image="assets/redRock.png"
                self.redRockNum+=1
            else: 
                image="assets/rock.png"
            self.rocks.append(sprites.Rocks(self.globalX, random.randint(200, 800), random.randint(50, const.HEIGHT-150), image))
            for rock in self.rocks:
                if rock.rect.colliderect(self.rocks[i].rect) or self.player.rect.colliderect(self.rocks[i].rect):
                    self.rocks[i].x, self.rocks[i].y=random.randint(200, 800), random.randint(50, const.HEIGHT-150)
                    self.rocks[i].rect.x, self.rocks[i].rect.y=self.rocks[i].x, self.rocks[i].y
                    #looping so it works
                    while self.player.rect.colliderect(self.rocks[i].rect):
                        oldX=self.rocks[i].x
                        self.rocks[i].x, self.rocks[i].y=random.randint(200, 800), random.randint(50, const.HEIGHT-150)
                        self.rocks[i].rect.x, self.rocks[i].rect.y=self.rocks[i].x, self.rocks[i].y

        #geese
        self.geese=[]
        bowGooseNum=0
        for i in range(5):
            if random.randint(0,10)>=5:
                image="assets/bowGoose.png"
                bowGooseNum+=1
            else:
                image="assets/goose.png"
            self.geese.append(sprites.Geese(random.randint(self.maxX+30, self.minX*-1+const.WIDTH-130), random.randint(30, const.HEIGHT-130), image))

                        
        #other ducks
        hasPineapple=[False, False, False, False, False]
        duckWithPineapple=random.randint(0,4)
        hasPineapple[duckWithPineapple]=True
        duckColours=["RED", "ORANGE", "GREEN", "BLUE", "PURPLE"]
        questions=[("How many of the rocks are red?", " "+str(self.redRockNum)), ("What colour is the that stole the pineapple?"," "+duckColours[duckWithPineapple]), ("How many stickfigures are hidden in the grass?", " 7"), ("How many rocks are there?", " "+str(self.numRocks)), ("How many of the swans have bows?", " "+str(bowGooseNum))]
        self.ducks=[]
        
        for i in range(5):
            self.ducks.append(sprites.Ducks(self.globalX, random.randint(self.maxX+30, self.minX*-1+const.WIDTH-130), random.randint(60, const.HEIGHT-130), questions[i][0], i, questions[i][1], hasPineapple[i]))
        self.finishedDucks=[]

        
        #for the scenes
        self.sceneNum=0  
        self.timer=0
        self.ducksArrived=[]
        self.angle=0
        self.ducksAtStair=[]
        end=const.WIDTH
        self.finalXList=[end-100, end-250, end-200, end-130, end-220]
        self.finalYList=[300, 200, 400, 200, 300]
        self.disappearanceHeight=16000
        self.disappearanceWidth=25000
        self.disappearance=pygame.transform.scale(pygame.image.load("assets/fadeOut.png"), (const.WIDTH, const.HEIGHT))

        #buttons
        self.skipButton=Button(const.WIDTH-120, const.HEIGHT-80, 110, 70, "assets/skipButton.png", "assets/skipButtonPressed.png")
        self.replayButton=Button(const.WIDTH//2, const.HEIGHT//2, 150, 150, "assets/replayButton.png", "assets/replayButtonPressed.png")

    def restart(self):
        #copy and paste of everything above
        self.globalX=0
        self.minX=-1200
        self.maxX=0
        self.player=sprites.Player(self.minX, self.maxX)
        self.background=sprites.Background(self.globalX, self.minX)
        self.gameTimer=0
        self.highScore=False

        #rocks
        self.numRocks=random.randint(5,12)
        self.rocks=[]
        self.redRockNum=0
        for i in range(self.numRocks):
            if random.randint(0,10)>=7:
                image="assets/redRock.png"
                self.redRockNum+=1
            else: 
                image="assets/rock.png"
            self.rocks.append(sprites.Rocks(self.globalX, random.randint(200, 800), random.randint(50, const.HEIGHT-150), image))
            for rock in self.rocks:
                if rock.rect.colliderect(self.rocks[i].rect) or self.player.rect.colliderect(self.rocks[i].rect):
                    self.rocks[i].x, self.rocks[i].y=random.randint(200, 800), random.randint(50, const.HEIGHT-150)
                    self.rocks[i].rect.x, self.rocks[i].rect.y=self.rocks[i].x, self.rocks[i].y
                    #looping so it works
                    while self.player.rect.colliderect(self.rocks[i].rect):
                        oldX=self.rocks[i].x
                        self.rocks[i].x, self.rocks[i].y=random.randint(200, 800), random.randint(50, const.HEIGHT-150)
                        self.rocks[i].rect.x, self.rocks[i].rect.y=self.rocks[i].x, self.rocks[i].y

        #geese
        self.geese=[]
        bowGooseNum=0
        for i in range(5):
            if random.randint(0,10)>=5:
                image="assets/bowGoose.png"
                bowGooseNum+=1
            else:
                image="assets/goose.png"
            self.geese.append(sprites.Geese(random.randint(self.maxX+30, self.minX*-1+const.WIDTH-130), random.randint(30, const.HEIGHT-130), image))

                        
        #other ducks
        hasPineapple=[False, False, False, False, False]
        duckWithPineapple=random.randint(0,4)
        hasPineapple[duckWithPineapple]=True
        duckColours=["RED", "ORANGE", "GREEN", "BLUE", "PURPLE"]
        questions=[("How many of the rocks are red?", " "+str(self.redRockNum)), ("What colour is the that stole the pineapple?"," "+duckColours[duckWithPineapple]), ("How many stickfigures are hidden in the grass?", " 7"), ("How many rocks are there?", " "+str(self.numRocks)), ("How many of the swans have bows?", " "+str(bowGooseNum))]
        self.ducks=[]
        
        for i in range(5):
            self.ducks.append(sprites.Ducks(self.globalX, random.randint(self.maxX+30, self.minX*-1+const.WIDTH-130), random.randint(60, const.HEIGHT-130), questions[i][0], i, questions[i][1], hasPineapple[i]))
        self.finishedDucks=[]

        
        #for the scenes
        self.sceneNum=0  
        self.timer=0
        self.ducksArrived=[]
        self.angle=0
        self.ducksAtStair=[]
        end=const.WIDTH
        self.finalXList=[end-100, end-250, end-200, end-130, end-220]
        self.finalYList=[300, 200, 400, 200, 300]
        self.disappearanceHeight=16000
        self.disappearanceWidth=25000
        self.disappearance=pygame.transform.scale(pygame.image.load("assets/fadeOut.png"), (const.WIDTH, const.HEIGHT))

        #buttons
        self.skipButton=Button(const.WIDTH-120, const.HEIGHT-80, 110, 70, "assets/skipButton.png", "assets/skipButtonPressed.png")
        self.replayButton=Button(const.WIDTH//2, const.HEIGHT//2, 150, 150, "assets/replayButton.png", "assets/replayButtonPressed.png")
        

#buttons
class Button():
    def __init__(self, x, y, width, height, imageHovered, imageNorm):
        self.x=x
        self.y=y
        self.width=width
        self.height=height
        self.hoveredOver=False
        image=pygame.image.load(imageHovered)
        self.imageHovered=pygame.transform.scale(image, (width, height))
        image=pygame.image.load(imageNorm)
        self.imageNormal=pygame.transform.scale(image, (width, height))
        self.image=self.imageNormal

    def update(self):
        #checking if te mouse is hovered over it
        mouseX, mouseY=pygame.mouse.get_pos()
        if mouseX>self.x and mouseX<self.x+self.width and mouseY>self.y and mouseY<self.y+self.height:
            self.image=self.imageHovered
            self.hoveredOver=True
        else:
            self.image=self.imageNormal
            self.hoveredOver=False

    def draw(self):
        const.SCREEN.blit(self.image, (self.x, self.y))
        self.update()



#creating the stuff 
game=Game()
