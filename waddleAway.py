import pygame
import random
from sys import exit

# Game setup
screenWidth  = 800
screenHeight = 600
pygame.init()
screen = pygame.display.set_mode((screenWidth,screenHeight)) # the window size
pygame.display.set_caption('Waddle Away') # Sets the title on the title bar
clock = pygame.time.Clock() 
game_font = pygame.font.Font('PixelizedHandwritingRegular-8jz2.ttf', 40) # None=default font

# Classes
class nailsDir(object):
    def __init__(self, nailX = (100, 736), nailY = (-100, -64), nailVel = (-5, -3)):
        self.nailX   = random.randint(*nailX)
        self.nailY   = random.randint(*nailY)
        self.nailVel = random.randint(*nailVel)

# Assets
background = pygame.image.load('lemonadeStandBackground.png')
duck       = pygame.image.load('duck165x171.png').convert_alpha()
nail       = pygame.image.load('nailVert.png').convert_alpha()
nailedDuck = pygame.image.load('nailedDuck.png').convert_alpha()
# Variables
duckX,  duckY  = 165, 350
duckVel        = 5
nailX,  nailY  =  64, 64
nailVX, nailVY =  -3, -7
nailCount      = 0
score          = 0
nails          = []
gameOver       = False
nailsDodged    = 0

# Sound
pygame.mixer.init()
quack = pygame.mixer.Sound("quack.wav")

# Displays
#score_text = game_font.render(f'{score}',False,'Red') # Text, Anti-aliasing, color
font = pygame.font.Font(None, 50)

# Game loop
running = True
while running:
    # detect player input
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False
    movement = pygame.key.get_pressed()
    if movement[pygame.K_a]:
        duckX -= duckVel
    if movement[pygame.K_LEFT]:
        duckX -= duckVel
    if movement[pygame.K_d]:
        duckX += duckVel
    if movement[pygame.K_RIGHT]:
        duckX += duckVel
    
    # Difficulty
    difficulty = 1
    if nailsDodged > difficulty:
        difficulty += 1
        print(f"Difficulty: {difficulty}")
    
    # Nails
    if nailCount < difficulty:
        nails.append(nailsDir())
        nailCount += 1
    for i in range(len(nails)):
        #nails[i].nailX += nails[i].nailVel
        nails[i].nailY -= nails[i].nailVel

    # Hitboxes
    if gameOver == False:
        duckBeak   = pygame.Surface((18,18))
        duckBeak.set_alpha(0)
        beakHitBox = duckBeak.get_rect(x=(duckX+144), y=(duckY+33))
        '''
        for i in range(len(nails)):
            nailBoxes = []
            nailBox = pygame.Surface((6,3)
            nailBox.set_alpha(0)
            nailHitBox = nailBox.get_rect(x=(nails[i].nailX+13), y=(nails[i].nailY+60))
            nailBoxes.append(nailBox)

        
        '''
        
        nailBox    = pygame.Surface((6, 3))
        nailBox.set_alpha(0)
        nailHitBox = nailBox.get_rect(x=(nails[0].nailX+13), y=(nails[0].nailY+60))

    # Nail to beak impalement
    if beakHitBox.colliderect(nailHitBox):
        print("hit")

        for i in range(len(nails)):
            nails[i].nailY = 700
        gameOver = True

    if gameOver == False:
        # Continue Game
        screen.blit(background, (0,0))
#        screen.blit(score_text,(800-score_text.get_width()-10,10))
        for i in range(len(nails) -1, -1, -1):
            screen.blit(nail, (nails[i].nailX, nails[i].nailY))
            if nails[i].nailX < -50 or nails[i].nailY > 650:
                nails.pop(i)
                nailCount -= 1
                nailsDodged += 1
                
        screen.blit(duck, (duckX, duckY))
        screen.blit(duckBeak, beakHitBox)
    else:
        # Game Lost
        #print("game over")
        screen.blit(background, (0,0))
        screen.blit(nailedDuck, (duckX-35, duckY+60))
        quack.play()
        
    while gameOver:
        nailCount   = 0
        nailsDodged = 0
        difficulty  = 1
        nails       = []
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key == pygame.K_y:
                    gameOver = False   # Play again
                elif event.key == pygame.K_n:
                    pygame.quit()  # Quit
                    exit()
        msg1 = font.render("Game Over!", True, (255, 0, 0))
        msg2 = font.render("Play again? (Y/N)", True, (255, 0, 0))
        screen.blit(msg1, ((screenWidth*.5)-(msg1.get_width()*.5), 150))
        screen.blit(msg2, ((screenWidth*.5)-(msg2.get_width()*.5), 220))
        pygame.display.update()  # updates display surface (screen)
        clock.tick(60)  # frame rate ~60 fps
        

    pygame.display.update()  # updates display surface (screen)
    clock.tick(60)  # frame rate ~60 fps

pygame.quit()


'''
fix game over message
give all spawned nails a hitbox
'''