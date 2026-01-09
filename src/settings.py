import pygame as pg, math, random, sys, os
from paths import IMAGES, SFX, MUSIC, FONTS
from images import *


os.chdir(os.path.dirname(os.path.abspath(__file__)))
pg.display.set_caption("Jetpack Joey")

# Initialize Pygame
pg.init()

# Screen Setup
HEIGHT = 720
WIDTH = 1200
screen = pg.display.set_mode((WIDTH, HEIGHT))

# Clock / Timers
pg.time.set_timer(pg.USEREVENT, 1000)
timer = pg.time.Clock()  # timer fps variable
FPS = 60
loopCount = 0
highscore = 0

# Font
jrFont = pg.font.Font(FONTS/'New Athletic M54.ttf', 60)
jrFonts = pg.font.Font(FONTS/'New Athletic M54.ttf', 40)
pixelFont = pg.font.Font(FONTS/'Pixeboy.ttf', 60)

# Class Lists
obstacles = []  # all the zaps in the game
rockets = []  # all the rockets in the game
coins = []  # all the coins in the game


class Game:
    def __init__(self):
        self.ceiling = 60
        self.ground = 600
        self.bgX = 0
        self.bgY = 0
        self.bgW = 1665
        self.bg2W = 1665
        self.bg2X = 1665
        self.bg2Y = 0
        self.bgSpeed = 10
        self.distance = 0

    # -----------------------------------------------------------------------------------------------------------------
    def drawBackground(self, bg, bg2):
        '''Blits Background Images'''
        screen.blit(bg, (self.bgX, self.bgY))
        screen.blit(bg2, (self.bg2X, self.bg2Y))

    def updateDistance(self, loopCount):
        '''Updates distance Counter'''
        if loopCount % 5 == 0:
            self.distance += 1

    def bgSpeedIncrease(self):
        '''Increases speed of Game after certain distance'''
        if self.distance == 500:
            self.bgSpeed = 12
        if self.distance == 1000:
            self.bgSpeed = 15
        if self.distance == 2000:
            self.bgSpeed = 20
