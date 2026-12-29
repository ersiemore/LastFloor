import pygame
import background_fx
import subtitle_fx
import game
from core.window import screen, rain_drops, RAIN_AREA
from core.images import bg
from core.buttons import buttons
from core.sounds import story_channel, voice_channel, background_audio, anonim_voice
from core.actions import transition
from core.phone import draw_phone, white_phone
from scenes.cabin import enter_cabin

glass_hitbox = pygame.Rect(270, 300, 50, 50)
bedroom_scenes = (
    "first_scene", "call", "after_call", "elevator", "hallway", "entrance"
)


def first_scene():
    if pygame.time.get_ticks() - game.call_start >= 60000:
        background_audio["phone"].stop()
        transition()
        subtitle_fx.play_voice(story_channel, background_audio["break_door"], "выломал", "ГОЛОС")
        game.scene = "first_death"
        return

    screen.blit(bg["firstscene"], (0, 0))
    background_fx.draw_rain(screen, rain_drops, RAIN_AREA)

    draw_phone()


def call():
    screen.blit(bg["firstscene"], (0, 0))
    background_fx.draw_rain(screen, rain_drops, RAIN_AREA)
    draw_phone()

    if game.call_step == 0:
        subtitle_fx.play_voice(voice_channel, anonim_voice["audio1"], "first", "НЕИЗВЕСТНАЯ")
        game.call_step = 1

    elif game.call_step == 1:
        if not voice_channel.get_busy():
            subtitle_fx.play_voice(voice_channel, anonim_voice["audio2"], "second", "НЕИЗВЕСТНАЯ")
            game.call_step = 2

    elif game.call_step == 2:
        if not voice_channel.get_busy():
            subtitle_fx.play_voice(voice_channel, anonim_voice["audio3"], "three", "НЕИЗВЕСТНАЯ")
            game.call_step = 3

    elif game.call_step == 3:
        if not voice_channel.get_busy():
            subtitle_fx.play_voice(voice_channel, anonim_voice["audio4"], "four", "НЕИЗВЕСТНАЯ")
            game.call_step = 4

    elif game.call_step == 4:
        if not voice_channel.get_busy():
            subtitle_fx.play_voice(voice_channel, anonim_voice["audio5"], "five", "НЕИЗВЕСТНАЯ")
            game.call_step = 5

    elif game.call_step == 5:
        if not voice_channel.get_busy():
            subtitle_fx.play_voice(voice_channel, anonim_voice["audio6"], "anonimdown", "НЕИЗВЕСТНАЯ")
            game.call_step = 6

    elif game.call_step == 6:
        if not voice_channel.get_busy():
            background_audio["breath"].stop()
            transition()
            background_audio["rain"].play(-1)
            game.scene = "after_call"


def after_call():
    screen.blit(bg["firstscene"], (0, 0))
    background_fx.draw_rain(screen, rain_drops, RAIN_AREA)
    buttons["sleep"].blit(screen, (1500, 800))
    buttons["leave"].blit(screen, (1500, 900))


def spawn_elevator():
    screen.blit(bg["elevator"], (0, 0))
    background_fx.draw_rain(screen, rain_drops, RAIN_AREA, elevator=True)

    if game.second_call_step == 0:
        subtitle_fx.play_voice(voice_channel, anonim_voice["audio7"], "зря", "НЕИЗВЕСТНАЯ")
        game.second_call_step = 1

    elif game.second_call_step == 1:
        if not voice_channel.get_busy():
            subtitle_fx.play_voice(voice_channel, anonim_voice["audio8"], "игру", "НЕИЗВЕСТНАЯ")
            game.second_call_step = 2
    if game.second_call_step == 2 and not voice_channel.get_busy():
        game.phone_visible = True

    if game.phone_visible:
        buttons["enter_elevator"].blit(screen, (1500, 900))


def hallway():
    screen.blit(bg["coridor"], (0, 0))
    buttons["leave"].blit(screen, (1500, 900))


def entrance():
    screen.blit(bg["entrance"], (0, 0))
    buttons["enter_elevator"].blit(screen, (1500, 900))


def draw_bedroom():
    if game.scene == "first_scene":
        first_scene()

    elif game.scene == "call":
        call()

    elif game.scene == "after_call":
        after_call()

    elif game.scene == "hallway":
        hallway()

    elif game.scene == "entrance":
        entrance()

    elif game.scene == "elevator":
        spawn_elevator()


def bedroom_events(event):
    if game.scene == "first_scene":
        if pygame.time.get_ticks() - game.call_start < 60000 and buttons["phone"].click(event):
            background_audio["phone"].stop()

            buttons["phone"].image = white_phone
            buttons["phone"].hover_image = white_phone

            background_audio["breath"].play(-1)

            game.call_step = 0
            game.scene = "call"

    elif game.scene == "after_call":
        if buttons["leave"].click(event):
            background_audio["rain"].stop()
            transition()
            game.scene = "hallway"
        elif buttons["sleep"].click(event):
            subtitle_fx.play_voice(story_channel, background_audio["off"], "off", "ГОЛОС")
            game.phone_visible = False
            game.second_call_step = 0
            game.scene = "elevator"

    elif game.scene == "hallway":
        if buttons["leave"].click(event):
            transition()
            game.scene = "entrance"

    elif game.scene == "entrance":
        if buttons["enter_elevator"].click(event):
            enter_cabin()

    elif game.scene == "elevator":
        if game.phone_visible and buttons["enter_elevator"].click(event):
            enter_cabin()
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if glass_hitbox.collidepoint(event.pos) and not game.window_clicked:
                background_audio["touch_glass"].play()
                game.window_clicked = True
