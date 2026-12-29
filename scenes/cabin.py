import pygame
import subtitle_fx
import game
from core.window import screen
from core.images import bg, elevator_panel
from core.buttons import buttons
from core.sounds import voice_channel, story_channel, background_audio, anonim_voice
from core.actions import transition, next_scene
from core.phone import normal_phone, hover_phone, draw_phone, white_phone

cabin_scenes = (
    "zero_floor", "second_call"
)


def enter_cabin():
    voice_channel.stop()
    story_channel.stop()
    background_audio["rain"].stop()
    game.floor = 0
    game.second_call_step = 0
    game.phone_visible = False
    transition()
    game.call_start = pygame.time.get_ticks()
    background_audio["phone"].play(-1)
    buttons["phone"].image = normal_phone
    buttons["phone"].hover_image = hover_phone
    game.scene = "zero_floor"


def zero_floor():
    screen.blit(bg["zero_floor"], (0, 0))
    draw_phone()


def second_call():
    screen.blit(bg["zero_floor"], (0, 0))

    if game.phone_visible:
        buttons["phone"].image = white_phone
        buttons["phone"].hover_image = white_phone
        draw_phone()

    if game.second_call_step == 0:
        subtitle_fx.play_voice(voice_channel, anonim_voice["audio9"], "long1", "НЕИЗВЕСТНАЯ")
        game.second_call_step = 1

    elif game.second_call_step == 1:
        if not voice_channel.get_busy():
            subtitle_fx.play_voice(voice_channel, anonim_voice["audio10"], "long2", "НЕИЗВЕСТНАЯ")
            game.second_call_step = 2

    elif game.second_call_step == 2:
        if not voice_channel.get_busy():
            subtitle_fx.play_voice(voice_channel, anonim_voice["audio11"], "long3", "НЕИЗВЕСТНАЯ")
            game.second_call_step = 3

    elif game.second_call_step == 3:
        if not voice_channel.get_busy():
            game.phone_visible = False
            game.scene_start = pygame.time.get_ticks()
            game.second_call_step = 4
            background_audio["sololift"].play(-1)

    elif game.second_call_step == 4:
        elevator_panel.blit(screen, 1)
        draw_phone()


def draw_cabin():
    if game.floor == 0 and game.scene == "zero_floor":
        zero_floor()

    elif game.scene == "second_call":
        second_call()


def cabin_events(event):
    if game.floor == 0 and game.scene == "zero_floor":
        if buttons["phone"].click(event):
            background_audio["phone"].stop()
            game.second_call_step = 0
            game.phone_visible = True
            game.scene = "second_call"

    elif game.scene == "second_call":
        if game.second_call_step == 4:
            if elevator_panel.click(event, 1):
                game.floor = 1
                next_scene("1_floor")
