import pygame as pg
import random
from settings import *


class Obstacle:
    def __init__(self, y1, x2, y2, w):  # Setting Class Variables
        self.x1 = WIDTH + 70
        self.y1 = random.randint(60, 500)
        self.x2 = x2
        self.y2 = y2
        self.w = 70
        self.lineW = 30
        self.lineS = (self.x1, self.y1)
        self.lineE = (self.x2, self.y2)
        self.hitbox = [pg.Rect(self.x1, self.y1, self.w, self.w), pg.Rect(self.x2, self.y2, self.w, self.w)]

    def checkCollide(self, playerHitbox):
        '''Checks for Collision'''
        for i in range(2):
            if playerHitbox.colliderect(self.hitbox[i]) or playerHitbox.clipline(self.lineS, self.lineE):
                return True
            return False

    def move(self, bgSpeed):  # AKA UPDATE
        self.x1 -= bgSpeed
        self.x2 -= bgSpeed
        self.lineS = (self.x1 + self.w // 2, self.y1 + self.w // 2)
        self.lineE = (self.x2 + self.w // 2, self.y2 + self.w // 2)
        self.hitbox = [pg.Rect(self.x1, self.y1, self.w, self.w), pg.Rect(self.x2, self.y2, self.w, self.w)]


# Override #
class Zap1(Obstacle):
    def __init__(self):
        super().__init__(y1=0, x2=0, y2=0, w=0)
        self.x2 = self.x1
        self.y2 = self.y1 + self.w * 2

    def draw(self):
        for i in range(2):
            zap_rect = zap_img.get_rect(center=(self.x1 + 40, self.y1 + 100))
        screen.blit(zap_img, zap_rect)


class Zap2(Obstacle):
    def __init__(self):
        super().__init__(y1=0, x2=0, y2=0, w=0)
        self.x2 = self.x1 + self.w * 2
        self.y2 = self.y1

    def draw(self):
        for i in range(2):
            zap2_rect = zap2_img.get_rect(center=(self.x1 + 105, self.y2 + 40))
        screen.blit(zap2_img, zap2_rect)


class Zap3(Obstacle):
    def __init__(self):
        super().__init__(y1=0, x2=0, y2=0, w=0)
        self.x2 = self.x1 - self.w * 3
        self.y2 = self.y1 + self.w * 3

    def draw(self):
        for i in range(2):
            zap3_rect = zap3_img.get_rect(center=(self.x1 - 70, self.y2 - 70))
        screen.blit(zap3_img, zap3_rect)


class Zap4(Obstacle):
    def __init__(self):
        super().__init__(y1=0, x2=0, y2=0, w=0)
        self.x2 = self.x1 + self.w * 2
        self.y2 = self.y1 + self.w * 2

    def draw(self):
        zap4_rect = zap4_img.get_rect(center=(self.x1 + 100, self.y2 - 40))
        screen.blit(zap4_img, zap4_rect)


class Zap5(Obstacle):
    def __init__(self):
        super().__init__(y1=0, x2=0, y2=0, w=0)
        self.x2 = self.x1
        self.y2 = self.y1 + self.w * 4

    def draw(self):
        zap5_rect = zap5_img.get_rect(center=(self.x1 + 40, self.y2 - 110))
        screen.blit(zap5_img, zap5_rect)


zap_list = [Zap1(), Zap2(), Zap3(), Zap4(), Zap5()]

# def draw(self):  # Draw Hitboxes
#     for i in range(2):
#         pg.draw.rect(screen, (255, 0, 0), self.hitbox[i])
#     pg.draw.line(screen, (255, 0, 0), self.lineS, self.lineE, self.lineW)
