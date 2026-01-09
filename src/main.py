# ----------------------------------------------------------
# Programmer: Ivan Zhuo
# Date: 6/09/2023
# File Name: jetpack.py
# Description: JETPACK JOEY FLIES THROUGH THE SKIES
#              COLLECTING COINS AND DODGING DIFFERENT
#              OBSTACLES AND ROCKETS.
# ----------------------------------------------------------
from settings import *
from images import *
from character import *
from obstacles import *
from rockets import *
from explosion import *
from coins import *
from sound import *
from settings import FONTS


# ---------------------------------------------------------------------------------------------------------------------
# Defining Classes
game = Game()
player = Player(game.ceiling, game.ground)
rocket = Rocket()
coin = Coin()
explosion = Explosion()


# ---------------------------------------------------------------------------------------------------------------------
# Functions
def generateObjects(loopCount):
    '''Generates all Objects in Game'''
    # ---------------------------------------------------------------------------------------------------------------------
    # Generating Zaps/Obstacles
    if loopCount % (FPS * 2) == 0:  # every one second it generates a new zap
        num = random.randint(1, 5)  # Randomly selects different zaps to generate
        if num == 1:
            obstacles.append(Zap1())
        elif num == 2:
            obstacles.append(Zap2())
        elif num == 3:
            obstacles.append(Zap3())
        elif num == 4:
            obstacles.append(Zap4())
        elif num == 5:
            obstacles.append(Zap5())
    # ------------------------------------------------------------------------------------------------------------
    # Generating Rockets
    if loopCount % (FPS) == 0:  # every 5 loops
        if rocket.trackPlayer():  # When the Counter is greater than 0
            rocket.countdown -= 1
            # print(rocket.countdown)
        if rocket.countdown == 1:  # MISSILE LOCKED IN
            rocket.y = player.y
        if rocket.detect():  # FIRE THE ROCKETTTTT
            rockets.append(rocket)  # loads rocket to list
            rocket.countdown = 10  # Resets Counter
            rocket.x = WIDTH + 50  # Places the rocket at the firing spot
    # ------------------------------------------------------------------------------------------------------------
    # Generating Coins
    if loopCount % (FPS * 3.5) == 0:  # Timer for Coin generation
        coins.append(coin)  # Appends a coin to the coin list
        coin.x = WIDTH + 40  # Sets X value


# ---------------------------------------------------------------------------------------------------------------
def startScreen():
    '''Start Screen Visuals'''
    game.drawBackground(bg, bg2)  # blit background
    screen.blit(titleCard, (0, 0))
    pg.display.update()  # REMEMBER TO DO THIS I LITERALLY SPENT 30 MINS TRYNA FIND A BUG AND IT WAS THIS


def redrawScreen():
    '''Draw Main Game Loop'''
    game.drawBackground(bg, bg2)  # blit background
    generateObjects(loopCount)  # generating obstacles
    # ------------------------------------------------------------------------------------------------------------
    # Drawing Obstacle
    for zap in obstacles:  # Goes through list of zaps
        zap.move(game.bgSpeed)  # Moves the Zaps
        zap.draw()  # Draws the Zap
        if zap.checkCollide(player.hitbox):  # if zaps hit player
            zapper_die.play()
            player.zap_death = True  # For specific death Animation
            player.death = True
        if zap.x2 < -(zap.w * 5):  # removes zap from list if it leaves screen
            obstacles.remove(zap)
    # ------------------------------------------------------------------------------------------------------------
    # Drawing Rockets
    for missile in rockets:  # Goes through every rocket in game
        missile.move()  # Move Rockets
        missile.draw()  # Draw Rockets
        missile_launch.play()
        if missile.checkCollide(player.hitbox):  # If Player collides with Rocket
            missile_launch.stop()
            missile_hit.play()
            player.rocket_death = True  # Specific Death Animation
            player.death = True
        if missile.x < -(missile.w * 5):  # removes rocket from list if it leaves screen
            rockets.remove(missile)
    # ------------------------------------------------------------------------------------------------------------
    # WARNING SIGNS
    if rocket.countdown <= 3 and rocket.countdown > 1:  # Drawing Warning Tracker
        screen.blit(warning_img, (WIDTH - 40, player.y))
    # LOCKED IN
    elif rocket.countdown == 1:  # Locked in Warning Tracker
        screen.blit(firing_img, (WIDTH - 60, rocket.y - 10))
        missile_warning.play()
    # ------------------------------------------------------------------------------------------------------------
    # Drawing Coins
    for c in coins:  # Goes through every coin appended to the list
        c.move(game.bgSpeed)
        c.draw()  # Draws the coin
        if c.checkCollide(player.hitbox):  # Checks if Player collects coin
            coin.score += 1
            coin_pickup.play()
            coins.remove(c)
        if c.x < -coin.w:  # removes coin from list if it leaves screen
            coins.remove(c)
    # ------------------------------------------------------------------------------------------------------------
    # Elements
    distanceTxt = jrFont.render(str(game.distance) + "m", 1, (255, 255, 255))
    distanceTxt2 = jrFont.render(str(game.distance) + "m", 1, (0, 0, 0))
    coinTxt = jrFonts.render(str(coin.score), 1, (255, 255, 255))
    screen.blit(distanceTxt2, (22, 12))
    screen.blit(distanceTxt, (20, 10))
    screen.blit(coinTxt, (WIDTH - 45, 12))
    screen.blit(coin0, (WIDTH - 100, 17))
    # Draw & Load
    player.drawCharacter(screen)  # draw character
    player.update(loopCount)  # Updates Character Sprites
    coin.update(loopCount)  # Update Coin Sprites
    game.bgSpeedIncrease()  # Increases difficulty of game after set distance
    pg.display.update()  # Updates Display


def endScreen():
    '''All Endscreen Visuals'''
    game.drawBackground(bg, bg2)  # blit background
    if player.rocket_death:  # If a player dies from rocket
        game.drawBackground(bg, bg2)
        explosion.draw(player.x, player.y)
        explosion.explosion(player.rocket_death)
    if player.zap_death:  # If a player dies from Zaps
        for zap in obstacles:
            zap.draw()
        screen.blit(dead_zap, (player.x, player.y))
    # ------------------------------------------------------------------------------------------------------------
    # Elements
    highscoreTxt = pixelFont.render(str(highscore) + "M", 1, (255, 255, 255))
    coinTxt = (pg.font.Font(str(FONTS/"Pixeboy.ttf"),40)).render(str(coin.score), 1, (255, 255, 255))

    screen.blit(highscoreTxt, (WIDTH / 2 + 85, HEIGHT / 2 + 42))
    screen.blit(coinTxt, (WIDTH / 2 + 88, HEIGHT / 2 + 90))
    screen.blit(endCard, (0, 0))

    pg.display.update()


# ------------------------------------------------------------------------------------------------------------------
running = True
startgame = True
while running:  # Main Program Loops
    # --------------------------------------------------------------------------------------------------------------
    # Start game Loop
    while startgame:
        for event in pg.event.get():  # Checks for events
            if event.type == pg.QUIT:
                pg.quit()
            if event.type == pg.MOUSEBUTTONDOWN:
                inGame = True
                startgame = False
        startScreen()
    # ---------------------------------------------------------------------------------------------------------------
    # Main Game Loop
    while inGame:
        timer.tick(FPS)  # Sets game Timer (Very necessary)
        # -----------------------------------------------------------------------------------------------------------
        for event in pg.event.get():  # Checks for events
            if event.type == pg.QUIT:
                pg.quit()
            # -------------------------------------------------------------------------------------------------------
            # Controls
            if event.type == pg.KEYDOWN:
                if event.key == pg.K_SPACE:
                    player.flying = True
                    jetpack_fly.play()
                    if player.y > player.ground:
                        player.y = player.ground - 1
            if event.type == pg.KEYUP:
                if event.key == pg.K_SPACE:
                    player.flying = False
                    jetpack_fly.stop()

            if event.type == pg.MOUSEBUTTONDOWN:
                player.flying = True
                jetpack_fly.play()
                if player.y > player.ground:
                    player.y = player.ground - 1
            if event.type == pg.MOUSEBUTTONUP:
                player.flying = False
                jetpack_fly.stop()
        # -----------------------------------------------------------------------------------------------------------
        # Scrolling Background
        game.bgX -= game.bgSpeed
        game.bg2X -= game.bgSpeed
        if game.bgX < -game.bgW:  # Regenerates the first image in front of the second image
            game.bgX = -game.bg2W
            game.bgX = 0
            game.bg2X = bg2.get_width()
        # -----------------------------------------------------------------------------------------------------------
        # General Updates
        loopCount += 1
        game.updateDistance(loopCount)  # Updating Distance Counter
        player.fly()  # Fly Function
        redrawScreen()
        # -----------------------------------------------------------------------------------------------------------
        # Defining Highscore
        if game.distance > highscore:
            highscore = game.distance
        # -----------------------------------------------------------------------------------------------------------
        # Player Death Event
        if player.death:
            inGame = False
            gameOver = True
        pg.display.update()

    # ---------------------------------------------------------------------------------------------------------------
    # Game Over Loop
    while gameOver:
        keys = pg.key.get_pressed()  # Defining Keys Variable
        for event in pg.event.get():  # Checks for events
            if event.type == pg.QUIT or keys[pg.K_e]:
                gameOver = False
                running = False
        if keys[pg.K_r]:
            gameOver = False
            startgame = True
            # Reset Variables
            game = Game()
            player = Player(game.ceiling, game.ground)
            rocket = Rocket()
            coin = Coin()
            explosion = Explosion()
            rockets.clear()
            obstacles.clear()
            coins.clear()
        endScreen()

# Quit Pygame
pg.quit()
