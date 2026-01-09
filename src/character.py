import pygame as pg
from images import *
from settings import *
from sound import *


class Player:
    def __init__(self, ceiling, ground):  # Setting Class Variables
        self.x = 300  # starting positions
        self.y = 300
        self.r = 50
        self.gravity = 0.5
        self.velocity = 10
        self.velocity = max(-5, 5)
        self.ground = ground
        self.ceiling = ceiling
        self.hitbox = pg.Rect(self.x, self.y, self.r // 1.5, self.r)
        self.flying = False
        self.death = False
        self.zap_death = False
        self.rocket_death = False
        self.walking = False
        self.state = fly_img
        # sprites
        self.walkList = [walk1, walk2]
        self.index = 0
        self.walkImage = self.walkList[self.index]

    def update(self, loopCount):
        '''Updates Frames'''
        if loopCount % 5 == 0:
            self.index += 1
            if self.index >= len(self.walkList):
                self.index = 0

            if self.walking:
                if self.index % 2 == 0:
                    walkL.play()
                else:
                    walkR.play()

        self.walkImage = self.walkList[self.index]

    # ---------------------------------------------------------------------------------------------------------------
    def fly(self):  # Fly Function
        if self.flying:
            self.state = fly_img
            if self.velocity == 10:
                self.velocity += 0
            else:
                self.velocity += self.gravity
        else:
            self.state = fall_img
            if self.velocity == -10:
                self.velocity -= 0
            else:
                self.velocity -= self.gravity
        # -----------------------------------------------------------------------------------------------------------
        if self.y < self.ceiling and self.flying:  # Ceiling and Floor Borders
            self.velocity = 0
        elif self.y > self.ground:  # walking
            self.velocity = 0
            self.walking = True
        else:
            self.walking = False
        self.y -= self.velocity  # Character is always affected by velocity

    # ---------------------------------------------------------------------------------------------------------------
    def drawCharacter(self, screen):  # Insert Sprite Character (Goes into Redraw Loop)
        if self.walking:
            screen.blit(self.walkImage, (self.x, self.y))
        else:
            screen.blit(self.state, (self.x, self.y))  # Drawing Character Image
        self.hitbox = pg.Rect(self.x, self.y, self.r // 1.5, self.r)  # Update Hitbox
