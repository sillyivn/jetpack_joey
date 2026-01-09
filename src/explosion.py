from settings import *
from images import *


class Explosion:  # Explosion Animation
    def __init__(self):
        self.explosionList = [explosion1, explosion2, explosion3, explosion4, explosion5, explosion6, explosion7,
                              explosion8]
        self.index = 0
        self.explosionIMG = self.explosionList[self.index]

    def explosion(self, death_explode):
        '''updating frames'''
        if death_explode:
            if loopCount % 10 == 0:
                self.explosionIMG = self.explosionList[self.index]
                if self.index < len(self.explosionList) - 1:
                    self.index += 1

    def draw(self, player_x, player_y):
        '''draw explosion'''
        screen.blit(self.explosionIMG, (player_x, player_y))
