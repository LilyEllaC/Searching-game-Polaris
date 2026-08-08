import pygame
import constants as const
import utilities as util
# pylint: disable=no-member


class Player:
    def __init__(self):
        self.x=const.WIDTH//2
        self.y=const.HEIGHT//2
        self.width=130
        self.height=100
        self.speed=5
        self.allowedLeft=False
        self.allowedRight=True
        self.maxX=1000
        self.minX=-1000

        #image
        image=pygame.image.load("assets/Duck.png")
        self.image=pygame.transform.scale(image, (self.width, self.height))

    def move(self, keys, globalX):
        if keys[pygame.K_UP] and self.y>0:
            self.y-=self.speed
        if keys[pygame.K_DOWN] and self.y+self.height<const.HEIGHT:
            self.y+=self.speed

        if keys[pygame.K_LEFT] and self.allowedLeft:
            globalX+=self.speed
            #re-evaluate if allowed 
            if globalX>=self.maxX:
                self.allowedLeft=False
            if globalX>=self.minX:
                self.allowedRight=True
        if keys[pygame.K_RIGHT] and self.allowedRight:
            globalX-=self.speed
            #re-evaluate if allowed 
            if globalX<=self.minX:
                self.allowedRight=False
            if globalX<=self.maxX:
                self.allowedLeft=True
            

    def draw(self, globalX):
        keys=pygame.key.get_pressed()
        if keys!=None:
            self.move(keys, globalX)

        const.SCREEN.blit(self.image, (self.x, self.y))
