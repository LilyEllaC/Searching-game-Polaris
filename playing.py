import random
import pygame
import constants as const
import utilities as util
import infoForLevels 
from infoForLevels import gameStuff
# pylint: disable=no-member



#functions for giving the ducks an answer
def typing(event):
    print("wanting to type")
    # getting them to be allowed to type
    for duck in gameStuff.ducks:
        text=duck.answerStuff
        if text.mouseOver:
            print("Typing")
            if event.key == pygame.K_BACKSPACE:
                text.letter = " "
            else:
                text.letter+=event.unicode.upper()
            text = text.letter



def run():
    const.SCREEN.fill(const.LIGHT_GREEN)
    gameStuff.background.draw(gameStuff.globalX)
    util.toScreen("GAME", const.FONT75, const.BLACK, const.WIDTH // 2, 80)

    #drawing the sprites
    gameStuff.globalX=gameStuff.player.draw(gameStuff.globalX)
    for duck in gameStuff.ducks:
        duck.draw(gameStuff.globalX)
        
    for goose in gameStuff.geese:
        goose.draw(gameStuff.player.x, gameStuff.player.y, gameStuff.globalX)

    #collision stuff and drawing
    for rock in gameStuff.rocks:
        rock.draw(gameStuff.globalX)
        rock.checkCollisions(gameStuff.player)
        for goose in gameStuff.geese:
            rock.checkCollisions(goose)



    #collisions
    for goose in gameStuff.geese:
        if gameStuff.player.rect.colliderect(goose.rect):
            gameStuff.player.reset()
            gameStuff.globalX=0
            goose.positions=pygame.math.Vector2(random.randint(gameStuff.maxX+30, gameStuff.minX*-1+const.WIDTH-130), random.randint(30, const.HEIGHT-130))

