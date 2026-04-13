import pygame
import pymunk
import pymunk.pygame_util
import random
import math

SCREEN_WIDTH, SCREEN_HEIGHT = 800, 600
GROUND_Y = SCREEN_HEIGHT - 70
GRAVITY = 100
BLOCK_SIZE = 25
PROJECTILE_RADIUS = 10

COLLTYPE_PROJECTILE = 1
COLLTYPE_BLOCK = 2
COLLTYPE_EXPLOSIVE = 3
COLLTYPE_TARGET = 4
COLLTYPE_SOLID = 5


SLINGSHOT_IMAGE = pygame.transform.scale(
    pygame.image.load("images/slingshot.png"), (100, 100)
)

BG_IMAGE = pygame.transform.scale(
    pygame.image.load("images/background2.jpg"), (SCREEN_WIDTH, SCREEN_HEIGHT)
)

BIRD_IMAGE = pygame.transform.scale(
    pygame.image.load("images/bird.png"), (PROJECTILE_RADIUS*2, PROJECTILE_RADIUS*2)
)

BLOCK_IMAGE = pygame.transform.scale(
    pygame.image.load("images/rock.jpg"), (BLOCK_SIZE, BLOCK_SIZE)
)

INDESTRUCTIBLE_BLOCK_IMAGE = pygame.transform.scale(
    pygame.image.load("images/indestructible_block.png"), (BLOCK_SIZE, BLOCK_SIZE)
)

TNT_IMAGE = pygame.transform.scale(
    pygame.image.load("images/tnt.png"), (BLOCK_SIZE, BLOCK_SIZE)
)

PIG_IMAGE = pygame.transform.scale(
    pygame.image.load("images/pig.png"), (BLOCK_SIZE, BLOCK_SIZE)
)


BUTTON_WIDTH, BUTTON_HEIGHT = 100, 70

BUTTON_IMAGE = pygame.transform.scale(
    pygame.image.load("images/button.png"), (BUTTON_WIDTH, BUTTON_HEIGHT)
)
DARK_BUTTON_IMAGE = pygame.transform.scale(
    pygame.image.load("images/dark_button.png"), (BUTTON_WIDTH, BUTTON_HEIGHT)
)