import pygame
import constants as const
import utilities as util
from infoForLevels import game
import gameOver

def imageToScreen(imageName, x, y, width, height):
    image = pygame.image.load(imageName)
    image = pygame.transform.scale(image, (width, height))
    const.SCREEN.blit(image, (x, y))

def pointTowardsLocation(objStartImage, objX, objY, locaX, locaY):
    locationPositions=pygame.math.Vector2(locaX, locaY)
    positions=pygame.math.Vector2(objX, objY)
    difference=locationPositions-(positions.x, positions.y)

    #actually moving the thing
    difference.normalize_ip()
    #pointing the dude
    #angle
    angle=difference.angle_to(pygame.math.Vector2(1,0))
    image=pygame.transform.rotate(objStartImage, angle)
    return image


def showStart():
    game.background.draw(game.globalX)
    game.skipButton.draw()
    #duck sitting in the space wondering about where his friend is
    if game.sceneNum==0:
        #drawing player and rocks
        game.player.draw()
        for rock in game.rocks:
            rock.draw(game.globalX)

        #thought bubble stuff
        imageToScreen("assets/thoughtBubble.png", game.player.x+100, game.player.y-300, 300, 300)
        imageToScreen("assets/rainbowDuck.png", game.player.x+120, game.player.y-250, 200, 125)
        util.toScreen("?", const.FONT200, const.BLACK, game.player.x+330, game.player.y-200)
        util.toScreen("Where could he be?", const.FONT60, const.BLACK, const.WIDTH//2, 80)
        game.timer+=1/const.FPS

        if game.timer>4:
            game.sceneNum=1
            game.timer=0
    #view travels right stopping just at the bath and stairs
    elif game.sceneNum==1:
        #drawing player and rocks
        game.player.draw()
        for rock in game.rocks:
            rock.draw(game.globalX)
        for duck in game.ducks:
            const.SCREEN.blit(duck.image, (duck.x+game.globalX, duck.y))
        game.globalX-=10
        game.player.x-=10
        imageToScreen("assets/rainbowDuck.png", game.background.tubX+120, game.player.y-250, 130, 100)
        if game.globalX<game.minX:
            game.sceneNum=2
    #text appears wondering how to move it
    elif game.sceneNum==2:
        #drawing
        game.player.draw()
        for rock in game.rocks:
            rock.draw(game.globalX)
        for duck in game.ducks:
            const.SCREEN.blit(duck.image, (duck.x+game.globalX, duck.y))
        #stuff
        imageToScreen("assets/rainbowDuck.png", game.background.tubX+120, game.player.y-250, 130, 100)
        util.toScreen("What can I do?", const.FONT60, const.BLACK, const.WIDTH//2, 80)
        game.timer+=1/const.FPS

        if game.timer>3:
            game.sceneNum=3
            game.timer=0

    #on the way back the ducks are asking questions
    elif game.sceneNum==3:
        game.background.image=game.background.image2
        game.player.draw()
        for rock in game.rocks:
            rock.draw(game.globalX)
        for duck in game.ducks:
            duck.draw(game.globalX)

        #moving back
        game.globalX+=10
        game.player.x+=10
        if game.globalX>0:
            game.sceneNum=4

    #geese appear and honk angrily
    else:
        game.player.draw()
        for rock in game.rocks:
            rock.draw(game.globalX)
        for duck in game.ducks:
            duck.draw(game.globalX)
        for goose in game.geese:
            goose.draw(game.player.x, game.player.y, game.globalX)
            #play sound (hopefully)
        game.timer+=1/const.FPS
        
        if game.timer>2:
            game.sceneNum=0
            return "game"
    return "intro"


def showEnding():
    #basic stuff for all parts of the scene
    const.SCREEN.fill((106, 168, 79))
    game.background.draw(game.globalX)
    for duck in game.ducks:
        duck.draw(game.globalX)
        duck.hasPineapple=False
    game.player.draw()
    game.background.duckImageFlipped=pointTowardsLocation(game.background.duckImage, game.background.duckX, game.background.duckY, game.player.x, game.player.y)
    game.skipButton.draw()

    #geese disappear and screen moves more sideways
    if game.sceneNum==0:
        game.globalX-=10
        if game.player.y>const.HEIGHT//2:
            game.player.y-=60/const.FPS
        elif game.player.y<const.HEIGHT//2-20:
            game.player.y+=60/const.FPS
        if game.globalX<game.minX-200:
            game.sceneNum=1
            game.ducks[0].arrived=False
            game.ducks[1].arrived=False
            game.ducks[2].arrived=False
            game.ducks[3].arrived=False
            game.ducks[4].arrived=False
        
        game.background.duckX=game.background.tubX+100
        util.toScreen("We have to save my friend!", const.FONT60, const.BLACK, const.WIDTH//2, 80)

    #ducks move towards the stairs
    elif game.sceneNum==1:
        #gameStuff.player.x+=1

        game.ducks[0].move(game.globalX, const.WIDTH-770, 5)
        game.ducks[1].move(game.globalX, const.WIDTH-770, 105)
        game.ducks[2].move(game.globalX, const.WIDTH-770, 235)
        game.ducks[3].move(game.globalX, const.WIDTH-640, 235)
        game.ducks[4].move(game.globalX, const.WIDTH-540, 235)

        #moving rainbox ducko
        if game.background.duckX>const.WIDTH-500:
            game.background.duckX-=10/const.FPS
        else: 
            game.background.duckX=game.background.tubX+100
        if game.player.y>const.HEIGHT//2:
            game.player.y-=60/const.FPS
        elif game.player.y<const.HEIGHT//2-20:
            game.player.y+=60/const.FPS


        duckPositions=[0, 0, 45, 90, 90]
        #seeing when its donw
        for duck in game.ducks:
            if duck.arrived and duck not in game.ducksArrived:
                duck.image=pygame.transform.rotate(duck.startingImage, duckPositions[duck.number])
                game.ducksArrived.append(duck)
        if len(game.ducksArrived)==5:
            game.sceneNum=2
    #stair moves down
    elif game.sceneNum==2:
        game.background.stairY+=20/const.FPS
        for duck in game.ducks:
            duck.speed=20/const.FPS
        game.ducks[0].move(game.globalX, const.WIDTH-770, 105)
        game.ducks[1].move(game.globalX, const.WIDTH-770, 205)
        game.ducks[2].move(game.globalX, const.WIDTH-770, 335)
        game.ducks[3].move(game.globalX, const.WIDTH-640, 335)
        game.ducks[4].move(game.globalX, const.WIDTH-540, 335)
        if game.player.y>const.HEIGHT//2:
            game.player.y-=60/const.FPS
        elif game.player.y<const.HEIGHT//2-20:
            game.player.y+=60/const.FPS

        if game.background.stairY>120:
            game.sceneNum=3
        util.toScreen("We're moving it!", const.FONT60, const.BLACK, const.WIDTH//2, 80)

    #stairs move to the edge of the tub
    elif game.sceneNum==3:
        game.background.moving=True
        game.background.stairX+=20/const.FPS

        game.ducks[0].move(game.globalX, const.WIDTH-700, 105)
        game.ducks[1].move(game.globalX, const.WIDTH-700, 205)
        game.ducks[2].move(game.globalX, const.WIDTH-720, 335)
        game.ducks[3].move(game.globalX, const.WIDTH-610, 335)
        game.ducks[4].move(game.globalX, const.WIDTH-510, 335)

        if game.background.stairX>750:
            game.sceneNum=4
            game.ducks[0].arrived=False
            game.ducks[1].arrived=False
            game.ducks[2].arrived=False
            game.ducks[3].arrived=False
            game.ducks[4].arrived=False
    elif game.sceneNum==4:
        #moving top three ducks up
        game.ducks[0].y-=50/const.FPS
        game.ducks[1].y-=50/const.FPS
        game.ducks[2].y-=50/const.FPS
        game.ducks[3].x+=20/const.FPS
        game.ducks[3].y+=20/const.FPS

        game.player.y-=60/const.FPS
        game.player.image=game.player.imageUp
        if game.player.y<200:
            game.sceneNum=5
        util.toScreen("I missed you!", const.FONT60, const.BLACK, const.WIDTH//2, 80)

    #player goes first and goes to friend
    elif game.sceneNum==5:
        game.player.x+=60/const.FPS
        game.player.image=game.player.imageRight
        if game.player.x>const.WIDTH-350:
            game.sceneNum=6
            game.player.image=game.player.imageDown
        util.toScreen("I missed you!", const.FONT60, const.BLACK, const.WIDTH//2, 80)
    #everyone else goes back to where they were
    elif game.sceneNum==6:
        game.ducks[0].y+=50/const.FPS
        game.ducks[1].y+=50/const.FPS
        game.ducks[2].y+=50/const.FPS
        game.ducks[3].x-=20/const.FPS
        game.ducks[3].y-=20/const.FPS

        if game.ducks[0].y>105:
            game.sceneNum+=1
            game.timer=0
        util.toScreen("I missed you!", const.FONT60, const.BLACK, const.WIDTH//2, 80)

    #screen shrinks to just the two friend duckos with words "Back Together"
    elif game.sceneNum==7:
        const.SCREEN.blit(game.disappearance, (0, 0))#(-game.disappearanceWidth//2, -game.disappearanceHeight//2))
        
        #game.disappearance=pygame.transform.scale(game.disappearance, (game.disappearanceWidth, game.disappearanceHeight))
        #if game.disappearanceHeight>const.HEIGHT:
           # game.disappearanceHeight*=0.99
            #game.disappearanceWidth*=0.99
        game.timer+=1/const.FPS
        if game.timer>2:
            game.timer=0
            game.highScore=gameOver.replaceTimes(game.gameTimer)
            return "showPoints"
        util.toScreen("And they were reunited", const.FONT60, const.WHITE, const.WIDTH//2, 80)


    #goes to play again screen with high scores?

    return "ending"