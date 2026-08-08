import pygame
import constants as const
import utilities as util
from infoForLevels import gameStuff

def imageToScreen(imageName, x, y, width, height):
    image = pygame.image.load(imageName)
    image = pygame.transform.scale(image, (width, height))
    const.SCREEN.blit(image, (x, y))

def showScene():
    gameStuff.background.draw(gameStuff.globalX)
    #duck sitting in the space wondering about where his friend is
    if gameStuff.sceneNum==0:
        #drawing player and rocks
        gameStuff.player.draw()
        for rock in gameStuff.rocks:
            rock.draw(gameStuff.globalX)

        #thought bubble stuff
        imageToScreen("assets/thoughtBubble.png", gameStuff.player.x+100, gameStuff.player.y-300, 300, 300)
        imageToScreen("assets/rainbowDuck.png", gameStuff.player.x+120, gameStuff.player.y-250, 200, 125)
        util.toScreen("?", const.FONT200, const.BLACK, gameStuff.player.x+330, gameStuff.player.y-200)
        util.toScreen("Where could he be?", const.FONT60, const.BLACK, const.WIDTH//2, 80)
        gameStuff.timer+=1/const.FPS

        if gameStuff.timer>4:
            gameStuff.sceneNum=1
            gameStuff.timer=0
    #view travels right stopping just at the bath and stairs
    elif gameStuff.sceneNum==1:
        #drawing player and rocks
        gameStuff.player.draw()
        for rock in gameStuff.rocks:
            rock.draw(gameStuff.globalX)
        for duck in gameStuff.ducks:
            const.SCREEN.blit(duck.image, (duck.x+gameStuff.globalX, duck.y))
        gameStuff.globalX-=10
        gameStuff.player.x-=10
        imageToScreen("assets/rainbowDuck.png", gameStuff.background.tubX+120, gameStuff.player.y-250, 130, 100)
        if gameStuff.globalX<gameStuff.minX:
            gameStuff.sceneNum=2
    #text appears wondering how to move it
    elif gameStuff.sceneNum==2:
        #drawing
        gameStuff.player.draw()
        for rock in gameStuff.rocks:
            rock.draw(gameStuff.globalX)
        for duck in gameStuff.ducks:
            const.SCREEN.blit(duck.image, (duck.x+gameStuff.globalX, duck.y))
        #stuff
        imageToScreen("assets/rainbowDuck.png", gameStuff.background.tubX+120, gameStuff.player.y-250, 130, 100)
        util.toScreen("What can I do?", const.FONT60, const.BLACK, const.WIDTH//2, 80)
        gameStuff.timer+=1/const.FPS

        if gameStuff.timer>3:
            gameStuff.sceneNum=3
            gameStuff.timer=0

    #on the way back the ducks are asking questions
    elif gameStuff.sceneNum==3:
        gameStuff.background.image=gameStuff.background.image2
        gameStuff.player.draw()
        for rock in gameStuff.rocks:
            rock.draw(gameStuff.globalX)
        for duck in gameStuff.ducks:
            duck.draw(gameStuff.globalX)

        #moving back
        gameStuff.globalX+=10
        gameStuff.player.x+=10
        if gameStuff.globalX>0:
            gameStuff.sceneNum=4

    #geese appear and honk angrily
    else:
        gameStuff.player.draw()
        for rock in gameStuff.rocks:
            rock.draw(gameStuff.globalX)
        for duck in gameStuff.ducks:
            duck.draw(gameStuff.globalX)
        for goose in gameStuff.geese:
            goose.draw(gameStuff.player.x, gameStuff.player.y, gameStuff.globalX)
            #play sound (hopefully)
        gameStuff.timer+=1/const.FPS
        
        if gameStuff.timer>2:
            return "game"
    return "intro"





    #game