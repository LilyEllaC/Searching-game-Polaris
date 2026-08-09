import random
import pygame
import constants as const
import utilities as util
from infoForLevels import game
# pylint: disable=no-member



#functions for giving the ducks an answer
def typing(event):
    # getting them to be allowed to type
    for duck in game.ducks:
        text=duck.answerStuff
        if text.mouseOver:
            if event.key == pygame.K_BACKSPACE:
                text.letter = " "
            else:
                text.letter+=event.unicode.upper()
            text = text.letter



def run():
    game.background.draw(game.globalX)
    util.toScreen("GAME", const.FONT75, const.BLACK, const.WIDTH // 2, 80)

    #drawing the sprites
    game.player.draw()
    game.globalX=game.player.move(game.globalX)

    for duck in game.ducks:
        duck.draw(game.globalX)
        duck.move(game.globalX, game.globalX+2200, duck.number*100+200)

        if duck.answerStuff.correct and duck not in game.finishedDucks:
            game.finishedDucks.append(duck)
        
    for goose in game.geese:
        goose.draw(game.player.x, game.player.y, game.globalX)

    #collision stuff and drawing
    for rock in game.rocks:
        rock.draw(game.globalX)
        rock.checkCollisions(game.player)
        for goose in game.geese:
            rock.checkCollisions(goose)



    #collisions
    for goose in game.geese:
        if game.player.rect.colliderect(goose.rect):
            game.player.reset()
            game.globalX=0
            goose.positions=pygame.math.Vector2(random.randint(game.maxX+30, game.minX*-1+const.WIDTH-130), random.randint(30, const.HEIGHT-130))

    game.gameTimer+=1/const.FPS
    #ending
    if len(game.finishedDucks)==5 and game.globalX<=game.minX:
        return "ending"
    return "game"
