import constants as const
import utilities as util
import infoForLevels
from infoForLevels import game

def show():
    const.SCREEN.fill(const.LIGHT_BLUE)

    util.toScreen("Congrats!", const.FONT60, const.BLACK, const.WIDTH//2, 50)
    util.toScreen("You finished in "+str(round(game.gameTimer))+" seconds!", const.FONT45,const.BLACK, const.WIDTH//2, 100)
    if game.highScore:
        print("celebration!")
        celebrate()

    #playing again
    game.replayButton.draw()
    
    return "showPoints"

#celebrating a new fastest time
def celebrate():
    util.toScreen("New fastest time!!!!", const.FONT40, const.DARK_BLUE, const.WIDTH//2, 400)


#fastest time stuff 
#check if the time is fastest
def checkIfFastest(time, fileName):
    #checking which is fastestlilyPython
    with open(fileName, 'r') as file:
        oldTime = file.readline().strip()
    print(str(time)+"  "+str(oldTime))
    if time<float(oldTime):
        print("fastest")
        newFastestTime=True
    else:
        newFastestTime=False
    return newFastestTime

    

#replacing the fastest time
def replaceTimes(time):
    if checkIfFastest(time, "topTime.txt"):
        with open("topTime.txt", 'w') as file:
            file.writelines(str(time))
        return True
    return False