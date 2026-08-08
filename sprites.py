import pygame
import constants as const
import utilities as util
# pylint: disable=no-member


class Player:
    def __init__(self, minX, maxX):
        self.x=const.WIDTH//2
        self.y=const.HEIGHT//2
        self.width=130
        self.height=100
        self.speed=10
        self.allowedLeft=False
        self.allowedRight=True
        self.maxX=maxX
        self.minX=minX

        #image
        image=pygame.image.load("assets/Duck.png")
        self.image=pygame.transform.scale(image, (self.width, self.height))
        self.imageRight=self.image
        self.imageLeft=pygame.transform.rotate(self.image, 180)
        self.imageUp=pygame.transform.rotate(self.image, 90)
        self.imageDown=pygame.transform.rotate(self.image, 270)

    def move(self, keys, globalX):
        if keys[pygame.K_UP] and self.y>0:
            self.y-=self.speed
            self.image=self.imageUp
        if keys[pygame.K_DOWN] and self.y+self.height<const.HEIGHT:
            self.y+=self.speed
            self.image=self.imageDown

        if keys[pygame.K_LEFT]:
            self.image=self.imageLeft
            if self.allowedLeft and self.allowedRight:
                globalX+=self.speed
                #re-evaluate if allowed 
                if globalX>=self.maxX:
                    print("X: "+str(globalX))
                    self.allowedLeft=False
                if globalX>=self.minX:
                    self.allowedRight=True
            elif self.x>0:
                self.x-=self.speed
                if self.x<const.WIDTH//2:
                    self.allowedRight=True
        if keys[pygame.K_RIGHT]:
            self.image=self.imageRight
            if self.allowedRight and self.allowedLeft:
                globalX-=self.speed
                #re-evaluate if allowed 
                if globalX<=self.minX:
                    print("X: "+str(globalX))
                    self.allowedRight=False
                if globalX<=self.maxX:
                    self.allowedLeft=True
            elif self.x+self.width<const.WIDTH:
                self.x+=self.speed
                if self.x>const.WIDTH//2:
                    self.allowedLeft=True
        return globalX

    def draw(self, globalX):
        keys=pygame.key.get_pressed()
        globalX=self.move(keys, globalX)
        const.SCREEN.blit(self.image, (self.x, self.y))
        return globalX

class Ducks:
    def __init__(self, globalX, x, y, text, number):
        self.x=globalX+x
        self.y=y
        self.text=text
        if y>const.HEIGHT//2:
            self.direction=90
        else: 
            self.direction=270

        ducks=["assets/redDuck.png", "assets/orangeDuck.png", "assets/greenDuck.png", "assets/blueDuck.png", "assets/purpleDuck.png"]
        image=pygame.image.load(ducks[number])
        self.image=pygame.transform.scale(image, (130, 100))
        self.image=pygame.transform.rotate(self.image, self.direction)

    def draw(self, globalX):
        const.SCREEN.blit(self.image, (self.x+globalX, self.y))
        util.toScreen(self.text, const.FONT30, const.BLACK, self.x+globalX, self.y-50)

class Background():
    def __init__(self, globalX):
        self.x=globalX
        self.y=0
        self.image=pygame.image.load("assets/grass.png")
        self.image=pygame.transform.scale(self.image,(2300, 900))

    def draw(self, globalX):
        self.x=globalX
        const.SCREEN.blit(self.image, (self.x, self.y))