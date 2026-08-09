import constants as const
import utilities as util
from infoForLevels import game

def show():
    const.SCREEN.fill(const.LIGHT_BLUE)

    util.toScreen("Congrats!", const.FONT60, const.BLACK, const.WIDTH//2, 50)
    util.toScreen("You finished in "+str(round(game.gameTimer))+" seconds!", const.FONT45,const.BLACK, const.WIDTH//2, 100)

    
    return "showPoints"