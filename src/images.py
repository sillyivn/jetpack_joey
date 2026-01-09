import pygame as pg
import os
from paths import IMAGES
bg = pg.image.load(str(IMAGES/"bg.jpg"))
bg2 = pg.image.load(str(IMAGES/"bg2.jpg"))
titleCard = pg.image.load(str(IMAGES/"title.png"))
endCard = pg.image.load(str(IMAGES/"endscreen.png"))

zap_img = pg.image.load(str(IMAGES/"zap.png"))
zap_img = pg.transform.scale_by(zap_img, 2.2)
zap2_img = pg.image.load(str(IMAGES/"zap1.png"))
zap_img = pg.transform.scale_by(zap_img, 0.8)
zap3_img = pg.image.load(str(IMAGES/"zap2.png"))
zap_img = pg.transform.scale_by(zap_img, 0.8)
zap4_img = pg.image.load(str(IMAGES/"zap3.png"))
zap_img = pg.transform.scale_by(zap_img, 0.8)
zap5_img = pg.image.load(str(IMAGES/"zap4.png"))
zap_img = pg.transform.scale_by(zap_img, 0.8)

# rockets
rocket_img = pg.image.load(str(IMAGES/"rocket.png"))
rocket_img = pg.transform.scale_by(rocket_img, 0.5)
warning_img = pg.image.load(str(IMAGES/"rocket warning.png"))
warning_img = pg.transform.scale_by(warning_img, 0.5)
firing_img = pg.image.load(str(IMAGES/"rocket warning almost.png"))
firing_img = pg.transform.scale_by(firing_img, 0.5)

# barry
walk1 = pg.image.load(str(IMAGES/"barry.png"))
walk2 = pg.image.load(str(IMAGES/"barry2.png"))
fall_img = pg.image.load(str(IMAGES/"barry_falling.png"))
fly_img = pg.image.load(str(IMAGES/"barry_rising.png"))
dead_zap = pg.image.load(str(IMAGES/"dead.png"))

# coin
coin0 = pg.image.load(str(IMAGES/"Coin0.png"))
coin1 = pg.image.load(str(IMAGES/"Coin1.png"))
coin2 = pg.image.load(str(IMAGES/"Coin2.png"))
coin3 = pg.image.load(str(IMAGES/"Coin3.png"))
coin4 = pg.image.load(str(IMAGES/"Coin4.png"))
coin5 = pg.image.load(str(IMAGES/"Coin5.png"))
coin6 = pg.image.load(str(IMAGES/"Coin6.png"))
coin7 = pg.image.load(str(IMAGES/"Coin7.png"))

# explosion
explosion1 = pg.image.load(str(IMAGES/"explosion1.png"))
explosion2 = pg.image.load(str(IMAGES/"explosion2.png"))
explosion3 = pg.image.load(str(IMAGES/"explosion3.png"))
explosion4 = pg.image.load(str(IMAGES/"explosion4.png"))
explosion5 = pg.image.load(str(IMAGES/"explosion5.png"))
explosion6 = pg.image.load(str(IMAGES/"explosion6.png"))
explosion7 = pg.image.load(str(IMAGES/"explosion7.png"))
explosion8 = pg.image.load(str(IMAGES/"explosion8.png"))