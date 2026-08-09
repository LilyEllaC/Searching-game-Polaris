import random 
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
        self.rect=self.image.get_rect()

    def reset(self):
        self.x=const.WIDTH//2
        self.y=const.HEIGHT//2
        self.allowedLeft=False
        self.allowedRight=True
        self.image=self.imageRight

    def move(self, globalX):
        keys=pygame.key.get_pressed()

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
                    self.allowedRight=False
                if globalX<=self.maxX:
                    self.allowedLeft=True
            elif self.x+self.width<const.WIDTH-200:
                self.x+=self.speed
                if self.x>const.WIDTH//2:
                    self.allowedLeft=True
        return globalX

    def draw(self):
        self.rect.x, self.rect.y=self.x, self.y
        const.SCREEN.blit(self.image, (self.x, self.y))
        pygame.draw.rect(const.SCREEN, const.ORANGE, self.rect, 2)


class Ducks:
    def __init__(self, globalX, x, y, text, number, answer, hasPineapple):
        self.x=globalX+x
        self.y=y
        self.number=number
        self.text=text
        self.answered=False
        if y>const.HEIGHT//2:
            self.direction=90
        else: 
            self.direction=270

        #images
        ducks=["assets/redDuck.png", "assets/orangeDuck.png", "assets/greenDuck.png", "assets/blueDuck.png", "assets/purpleDuck.png"]
        image=pygame.image.load(ducks[number])
        self.image=pygame.transform.scale(image, (130, 100))
        self.startingImage=self.image
        self.image=pygame.transform.rotate(self.image, self.direction)
        self.hasPineapple=hasPineapple
        if self.hasPineapple:
            self.pineappleImage=pygame.image.load("assets/pineapple.png")
            self.pineappleImage=pygame.transform.scale(self.pineappleImage, (50,100))
            self.pineappleImage=pygame.transform.rotate(self.pineappleImage, 45)
            

        #answer
        self.answerStuff=Answer(answer, x-50, y-40)
        self.answerBox=Boxes(x-50, y-40, 1)

        #moving stuff
        self.speed=7
        self.goalPositions=pygame.math.Vector2(0, 0)
        self.positions=pygame.math.Vector2(self.x, self.y)
        self.arrived=False

    def move(self, globalX, x, y):
        if self.answerStuff.correct:
            #follow the person when question answered
            self.goalPositions.x=x
            self.goalPositions.y=y
    
            difference=self.goalPositions-(self.positions.x+globalX, self.positions.y)
            distance=difference.length()
    
            #actually moving the thing
            if distance>self.speed:
                difference.normalize_ip()
                self.positions+=difference*self.speed
    
                #pointing the dude
                self.image=self.startingImage
                #angle
                angle=difference.angle_to(pygame.math.Vector2(1,0))
                self.image=pygame.transform.rotate(self.startingImage, angle)
            else: 
                self.arrived=True
            self.x, self.y=self.positions
        

    def draw(self, globalX):
        #pineapple
        if self.hasPineapple:
            const.SCREEN.blit(self.pineappleImage, (self.x-45+globalX, self.y+50))
        const.SCREEN.blit(self.image, (self.x+globalX, self.y))
        if self.answerBox.hovered:
            self.answerStuff.mouseOver=True
        else:
            self.answerStuff.mouseOver=False
        #having the stuff disappear shortly after being found
        if not (self.answerStuff.correct and self.answerStuff.timer>2):
            util.toScreen(self.text, const.FONT30, const.BLACK, self.x+globalX, self.y-50)
            self.answerBox.x=self.x-50+globalX
            self.answerStuff.x=self.x-50+globalX
            self.answerBox.hoveredOver()
            self.answerStuff.draw()

        
class Boxes:
    def __init__(self, x, y, colourNum):
        self.x = x
        self.y = y
        self.special = colourNum == 2
        self.width=100
        self.height=30
        self.hovered=False
        self.colourNum = 0
        self.colours = [const.WHITE, const.GRAY, const.RED, const.DARK_RED]
        self.colour = self.colours[colourNum]
        self.rect = (x, y, self.width, self.height)
        self.image = pygame.draw.rect(const.SCREEN, self.colour, self.rect)

    def hoveredOver(self):
        mouseX, mouseY = pygame.mouse.get_pos()
        # having it not flash
        if self.colourNum == 0 or self.colourNum == 1:
            self.colourNum = 0
            self.hovered=False
        else:
            self.colourNum = 2
            self.hovered=False
        # changing it
        if (
            (mouseX > self.x and mouseX < self.x + self.width)
            and (mouseY > self.y and mouseY < self.y + self.height)
            and self.colourNum % 2 == 0
        ):
            self.colourNum += 1
            self.hovered=True
        self.rect=(self.x, self.y, self.width, self.height)
        self.colour = self.colours[self.colourNum]
        self.image = pygame.draw.rect(const.SCREEN, self.colour, self.rect)

class Answer:
    def __init__(self, correctResponse, x, y):
        self.correct=True#########################debugging
        self.letter = " "
        self.font = const.FONT30
        self.correctResponse = correctResponse
        self.x = x + 2
        self.y = y + 2
        self.timer=0

        self.mouseOver = False

    def draw(self):
        if self.letter == self.correctResponse:
            self.correct=True
            self.timer+=1/const.FPS
            colour = const.GREEN
        else:
            colour = const.BLACK
        util.toScreenCorner(self.letter, self.font, colour, self.x, self.y)


class Geese:
    def __init__(self, x, y):
        self.x=x
        self.y=y
        self.width=140
        self.height=100
        image=pygame.image.load("assets/goose.png")
        self.image=pygame.transform.scale(image,(self.width, self.height))
        self.startingImage=self.image
        self.rect=self.image.get_rect()

        #chasing stuff
        self.speed=3
        self.goalPositions=pygame.math.Vector2(0, 0)
        self.positions=pygame.math.Vector2(self.x, self.y)

    def follow(self, goalX, goalY, globalX):
        self.goalPositions.x=goalX
        self.goalPositions.y=goalY

        difference=self.goalPositions-(self.positions.x+globalX, self.positions.y)
        distance=difference.length()

        #actually moving the thing
        if distance>self.speed:
            if distance<800:
                difference.normalize_ip()
                self.positions+=difference*self.speed

            #pointing the dude
            angle=difference.angle_to(pygame.math.Vector2(1,0))
            self.image=pygame.transform.rotate(self.startingImage, angle)

    def draw(self, goalX, goalY, globalX):
        self.follow(goalX, goalY, globalX)
        self.rect.x, self.rect.y=self.positions
        self.rect.x+=globalX
        const.SCREEN.blit(self.image, (self.positions.x+globalX, self.positions.y))
        pygame.draw.rect(const.SCREEN, const.ORANGE, self.rect, 2)


class Rocks:
    def __init__(self, globalX, x, y, image):
        self.x=globalX+x
        self.y=y
        self.width=130
        self.height=100
        if y>const.HEIGHT//2:
            self.direction=90
        else: 
            self.direction=270
        
        image=pygame.image.load(image)
        self.image=pygame.transform.scale(image, (self.width, self.height))
        self.image=pygame.transform.rotate(self.image, random.randint(0,360))
        self.rect=self.image.get_rect()


    def checkCollisions(self, sprite):
        if sprite.rect.colliderect(self.rect):
            if hasattr(sprite, 'positions'):
                sprite.x, sprite.y=sprite.positions
            #actually colliding
            if abs(sprite.x+sprite.width-self.x)<100:
                sprite.x-=10
            elif abs(self.x+self.width-sprite.x)<100:
                sprite.x+=10
            if abs(sprite.y+sprite.height-self.y)<100:
                sprite.y-=10
            elif abs(self.y+self.height-sprite.y)<100:
                sprite.y+=10

            #updating  posieions
            if hasattr(sprite, 'positions'):
                sprite.positions=pygame.math.Vector2(sprite.x, sprite.y)
        
    def draw(self, globalX):
        const.SCREEN.blit(self.image, (self.x+globalX, self.y))
        self.rect.x, self.rect.y=self.x+globalX, self.y
        pygame.draw.rect(const.SCREEN, const.ORANGE, self.rect, 2)


class Background():
    def __init__(self, globalX, minX):
        #background-background stuff
        self.x=globalX
        self.width=2300
        self.y=0
        self.image=pygame.image.load("assets/grass.png")
        self.image=pygame.transform.scale(self.image,(self.width, const.HEIGHT))
        image2=pygame.image.load("assets/grassWithFigures.png")
        self.image2=pygame.transform.scale(image2, (self.width, const.HEIGHT))

        #tub stuff
        self.tubX=globalX+self.width
        image=pygame.image.load("assets/bathtub.png")
        self.tubImage=pygame.transform.scale(image, (900, 530))
        self.tubImage=pygame.transform.rotate(self.tubImage, 90)

        #stair stuff
        self.moving=False
        self.stairWidth=210
        self.stairHeight=160
        self.stairX=self.tubX-self.stairWidth-30
        self.stairY=20
        image=pygame.image.load("assets/stairs.png")
        self.stairImage=pygame.transform.scale(image, (self.stairWidth, self.stairHeight))
        self.stairImage=pygame.transform.rotate(self.stairImage, 90)
        self.basicStairImage=self.stairImage

        #friend duck
        image=pygame.image.load("assets/rainbowDuck.png")
        self.duckImage=pygame.transform.scale(image, (130, 100))
        self.duckImageFlipped=pygame.transform.rotate(self.duckImage, 180)
        self.duckX=self.tubX+100
        self.duckY=300

        
    def draw(self, globalX):
        self.x=globalX
        const.SCREEN.blit(self.image, (self.x, self.y))
        self.tubX=globalX+self.width
        const.SCREEN.blit(self.tubImage, (self.tubX, self.y))
        if not self.moving:
            self.stairX=self.tubX-self.stairWidth-30
        const.SCREEN.blit(self.stairImage, (self.stairX, self.stairY))
        const.SCREEN.blit(self.duckImageFlipped, (self.duckX, self.duckY))
        print(str(self.duckX))