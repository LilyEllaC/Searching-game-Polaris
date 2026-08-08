import constants as const
import utilities as util
import infoForLevels 
from infoForLevels import gameStuff

def run():
    const.SCREEN.fill(const.LIGHT_GREEN)
    util.toScreen("GAME", const.FONT75, const.BLACK, const.WIDTH // 2, 80)
    gameStuff.player.draw(gameStuff.globalX)