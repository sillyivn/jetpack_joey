import pygame as pg
from paths import SFX, MUSIC

# SFX
missile_hit = pg.mixer.Sound(str(SFX/"missile_hit.wav"))
missile_hit.set_volume(0.5)
missile_launch = pg.mixer.Sound(str(SFX/"missile_launch.wav"))
missile_launch.set_volume(0.3)
missile_warning = pg.mixer.Sound(str(SFX/"missile_warning.wav"))
missile_warning.set_volume(0.2)
jetpack_fly = pg.mixer.Sound(str(SFX/"fly.mp3"))
jetpack_fly.set_volume(0.5)
zapper_die = pg.mixer.Sound(str(SFX/"zapper_die.wav"))
coin_pickup = pg.mixer.Sound(str(SFX/"coin_pickup.mp3"))
walkL = pg.mixer.Sound(str(SFX/"boots-step-left.mp3"))
walkL.set_volume(0.1)
walkR = pg.mixer.Sound(str(SFX/"boots-step-right.mp3"))
walkR.set_volume(0.2)

# Music
pg.mixer.music.load(str(MUSIC/"main_theme.mp3"))
pg.mixer.music.set_volume(0.2)
pg.mixer.music.play(loops=- 1)
