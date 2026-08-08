import pygame
import asyncio
import constants as const
import utilities as util
import playing

# important stuff
# pylint: disable=no-member
running=True
gameState="game"


async def main():
    global running, gameState
    pygame.init()
    while running:
        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                running=False

        if gameState=="game":
            playing.run()

        pygame.display.flip()
        const.CLOCK.tick(const.FPS)
        await asyncio.sleep(0)


if __name__ == "__main__":
    asyncio.run(main())
    pygame.quit()
