import constants as const
import utilities as util
import infoForLevels 
from infoForLevels import gameStuff

def run():
    const.SCREEN.fill(const.LIGHT_GREEN)
    gameStuff.background.draw(gameStuff.globalX)
    util.toScreen("GAME", const.FONT75, const.BLACK, const.WIDTH // 2, 80)

    gameStuff.globalX=gameStuff.player.draw(gameStuff.globalX)
    for duck in gameStuff.ducks:
        duck.draw(gameStuff.globalX)
    for goose in gameStuff.geese:
        goose.draw(gameStuff.player.x, gameStuff.player.y, gameStuff.globalX)
