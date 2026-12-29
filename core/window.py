import os

import pygame
import background_fx
import interaction_fx
import subtitle_fx

pygame.init()
try:
    pygame.mixer.init()
except pygame.error:
    os.environ["SDL_AUDIODRIVER"] = "dummy"
    pygame.mixer.init()
pygame.mixer.set_num_channels(16)
pygame.mixer.set_reserved(5)
clock = pygame.time.Clock()

WIDTH = 1920
HEIGHT = 1080
FPS = 60
RAIN_AREA = pygame.Rect(225, 0, 142, 420)

screen = pygame.display.set_mode(
    (WIDTH, HEIGHT), pygame.SCALED | pygame.FULLSCREEN
)
pygame.display.set_caption("Last Floor")

rain_drops = background_fx.create_rain(RAIN_AREA, count=8)
interaction_fx.load_panels()
subtitle_fx.load_panels()
