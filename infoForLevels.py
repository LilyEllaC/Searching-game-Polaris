import sprites


class Game():
    def __init__(self):
        self.globalX=0
        self.player=sprites.Player()
        self.background=sprites.Background(self.globalX)



#creating the stuff 
gameStuff=Game()
