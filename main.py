import pygame
import asyncio
import constants as const
import utilities as util
import infoForLevels
from infoForLevels import game
import playing
import scenes
import gameOver

# important stuff
# pylint: disable=no-member
running=True
gameState="intro"


async def main():
    global running, gameState
    pygame.init()
    while running:
        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                running=False
            if event.type==pygame.KEYDOWN:
                if gameState=="game":
                    playing.typing(event)
            if event.type==pygame.MOUSEBUTTONDOWN:
                if game.skipButton.image==game.skipButton.imageHovered:
                    if gameState=="intro": 
                        gameState="game"
                    elif gameState=="ending":
                        gameState="showPoints" 
                        game.highScore=gameOver.replaceTimes(game.gameTimer)
                if game.replayButton.image==game.replayButton.imageHovered:
                    infoForLevels.game.restart()
                    gameState="game"


        if gameState=="game":
            gameState=playing.run()
        elif gameState=="intro":
            gameState=scenes.showStart()
        elif gameState=="ending":
            gameState=scenes.showEnding()
        elif gameState=="showPoints":
            gameState=gameOver.show()

        pygame.display.flip()
        const.CLOCK.tick(const.FPS)
        await asyncio.sleep(0)


if __name__ == "__main__":
    asyncio.run(main())
    pygame.quit()
