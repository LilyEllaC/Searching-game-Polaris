import pygame
import asyncio
import constants as const
import utilities as util
import playing
import scenes

# important stuff
# pylint: disable=no-member
running=True
gameState="ending"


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
            gameState=playing.run()
        elif gameState=="intro":
            gameState=scenes.showStart()
        elif gameState=="ending":
            gameState=scenes.showEnding()

        pygame.display.flip()
        const.CLOCK.tick(const.FPS)
        await asyncio.sleep(0)


if __name__ == "__main__":
    asyncio.run(main())
    pygame.quit()
