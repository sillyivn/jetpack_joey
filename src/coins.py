import pygame as pg
from settings import *


class Coin:
    def __init__(self):
        self.x = WIDTH + 40
        self.y = random.randint(60, 500)
        self.w = 40
        self.score = 0
        self.collect = False
        self.hitbox = pg.Rect(self.x, self.y, self.w, self.w)

        # sprites
        self.coinList = [coin0, coin1, coin2, coin3, coin4, coin5, coin6, coin7]
        self.index = 0
        self.coinIMG = self.coinList[self.index]

    def update(self, loopCount):
        '''updates frames'''
        if loopCount % 3 == 0:
            self.index += 1
            if self.index >= len(self.coinList):
                self.index = 0
        self.coinIMG = self.coinList[self.index]

    def checkCollide(self, playerHitbox):
        '''Checks for collision'''
        if playerHitbox.colliderect(self.hitbox):
            return True
        return False

    def move(self, bgSpeed):
        '''Moves the Coin'''
        self.x -= bgSpeed
        self.hitbox = pg.Rect(self.x, self.y, self.w, self.w)

    def draw(self):
        '''Draws the Coin'''
        # pg.draw.rect(screen, (255,255,255), self.hitbox) #hitbox
        screen.blit(self.coinIMG, (self.x, self.y))
        self.hitbox = pg.Rect(self.x, self.y, self.w, self.w)
