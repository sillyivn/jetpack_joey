import pygame as pg
import random
from settings import *
from sound import *


class Rocket:
    def __init__(self):
        self.x = WIDTH + 40
        self.y = 0
        self.w = 40
        self.speed = 25
        self.hitbox = pg.Rect(self.x, self.y, self.w, self.w)
        self.countdown = 10  # seconds until launch
        self.launch = False

    def trackPlayer(self):
        '''If countdown is still counting down'''
        if self.countdown > 0:
            return True
        return False

    def detect(self):
        '''Once countdown is completed'''
        if self.countdown == 0:
            return True
        return False

    def move(self):
        '''move the rocket'''
        self.x -= self.speed

    def draw(self):
        '''draw the rocket'''
        self.hitbox = pg.Rect(self.x, self.y, self.w, self.w)
        screen.blit(rocket_img, (self.x, self.y - 30))

    def checkCollide(self, playerHitbox):
        '''check for collision'''
        if playerHitbox.colliderect(self.hitbox):
            return True
        return False
