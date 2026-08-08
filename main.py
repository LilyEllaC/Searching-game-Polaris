import pygame
import asyncio
import constants as const
import utilities as util
import playing
import intro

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

        if gameState=="game":
            playing.run()
        elif gameState=="intro":
            gameState=intro.showScene()

        pygame.display.flip()
        const.CLOCK.tick(const.FPS)
        await asyncio.sleep(0)


if __name__ == "__main__":
    asyncio.run(main())
    pygame.quit()
