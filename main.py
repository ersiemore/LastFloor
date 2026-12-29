import os
from pathlib import Path

os.chdir(Path(__file__).resolve().parent)

import pygame
import background_fx
import subtitle_fx
import game
from core.window import FPS, rain_drops, RAIN_AREA, screen, clock
from core.images import elevator_panel, subtitle_font, subtitle_name_font
from core.buttons import buttons
from core.sounds import background_audio
from scenes.menu import menu, press_escape, info, pause_events, pause, info_events, menu_events
from scenes.bedroom import bedroom_scenes, draw_bedroom, bedroom_events
from scenes.death import death_scenes, draw_death, death_events
from scenes.cabin import cabin_scenes, draw_cabin, cabin_events
from scenes.first_floor import first_floor_scenes, draw_first_floor, first_floor_events
from scenes.second_floor import second_floor_scenes, draw_second_floor, second_floor_events
from scenes.third_floor import third_floor_scenes, draw_third_floor, third_floor_events
from scenes.endings import endings_scenes, draw_endings, endings_events

background_audio["menu"].play(-1)
dt = 1 / FPS

while game.running:
    if game.scene != "pause":
        background_fx.update_rain(rain_drops, RAIN_AREA, dt)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            game.running = False

        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            press_escape()

        elif game.scene == "pause":
            pause_events(event)

        elif game.scene == "info":
            info_events(event)

        elif game.scene == "menu":
            menu_events(event)

        elif game.scene in bedroom_scenes:
            bedroom_events(event)

        elif game.scene in death_scenes:
            death_events(event)

        elif game.scene in cabin_scenes:
            cabin_events(event)

        elif game.scene in first_floor_scenes:
            first_floor_events(event)

        elif game.scene in second_floor_scenes:
            second_floor_events(event)

        elif game.scene in third_floor_scenes:
            third_floor_events(event)

        elif game.scene in endings_scenes:
            endings_events(event)

    for button in buttons.values():
        button.visible = False
    elevator_panel.visible = False

    if game.scene == "menu":
        menu()

    elif game.scene == "info":
        info()

    elif game.scene == "pause":
        pause()

    elif game.scene in bedroom_scenes:
        draw_bedroom()

    elif game.scene in death_scenes:
        draw_death()

    elif game.scene in cabin_scenes:
        draw_cabin()

    elif game.scene in first_floor_scenes:
        draw_first_floor()

    elif game.scene in second_floor_scenes:
        draw_second_floor()

    elif game.scene in third_floor_scenes:
        draw_third_floor()

    elif game.scene in endings_scenes:
        draw_endings()

    if game.scene != "pause":
        subtitle_fx.draw_subtitles(screen, subtitle_font, subtitle_name_font)
    pygame.display.flip()
    dt = min(clock.tick(FPS) / 1000, 0.05)


pygame.quit()
