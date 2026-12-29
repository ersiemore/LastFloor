import pygame
import background_fx
import subtitle_fx
import game
from core.window import screen, rain_drops, RAIN_AREA
from core.images import bg, fonts
from core.buttons import buttons
from core.sounds import voice_channel, background_audio, anonim_voice, story_channel
from core.actions import return_to_menu

death_scenes = (
    "first_death", "jumpscare", "first_return"
)


def first_death():
    draw_first_death()

    if game.call_step == 0:
        subtitle_fx.play_voice(voice_channel, background_audio["Lost"], "Lost", "ГОЛОС")
        game.call_step = 1

    elif game.call_step == 1 and not voice_channel.get_busy():
        subtitle_fx.play_voice(voice_channel, anonim_voice["audio12"], "anonimaudio13", "НЕИЗВЕСТНАЯ")
        game.mouth_open = False
        game.mouth_timer = pygame.time.get_ticks()
        game.call_step = 2

    elif game.call_step == 2 and voice_channel.get_busy():
        if pygame.time.get_ticks() - game.mouth_timer >= 120:
            game.mouth_open = not game.mouth_open
            game.mouth_timer = pygame.time.get_ticks()

    elif game.call_step == 2:
        game.scene = "jumpscare"
        game.jumpscare_start = pygame.time.get_ticks()
        subtitle_fx.play_voice(story_channel, background_audio["Jumpscare"], "Jumpscare", "ГОЛОС")


def draw_first_death():
    if game.call_step < 2:
        screen.blit(bg["scoop"], (0, 0))
    elif game.mouth_open:
        screen.blit(bg["open_mouth_anonim"], (0, 0))
    else:
        screen.blit(bg["close_mouth_anonim"], (0, 0))

    background_fx.draw_rain(
        screen, rain_drops, RAIN_AREA,
        death=bg["firstscene"], closeup=game.call_step >= 2
    )


def draw_jumpscare():
        screen.blit(bg["jumpscare"], (0, 0))
        if pygame.time.get_ticks() - game.jumpscare_start  >= 5000:
            game.scene = "first_return"


def draw_first_return():
    screen.blit(bg["first_return"], (0, 0))
    screen.blit(fonts["first"], fonts["first"].get_rect(center=(960, 430)))
    screen.blit(fonts["second"], fonts["second"].get_rect(center=(960, 530)))
    buttons["safe_return"].blit(screen, (810, 640))


def draw_death():
    if game.scene == "jumpscare":
        draw_jumpscare()

    elif game.scene == "first_death":
        first_death()

    elif game.scene == "first_return":
        draw_first_return()


def death_events(event):
    if game.scene == "first_return":
        if event.type == pygame.KEYDOWN and (
            event.key == pygame.K_r or event.scancode == pygame.KSCAN_R
        ):
            return_to_menu()

        elif buttons["safe_return"].click(event):
            return_to_menu()
