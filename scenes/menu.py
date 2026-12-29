import random

import pygame
import subtitle_fx
import menu_fx
import game
from core.window import screen
from core.images import menu_title_font, menu_text_font, pause_overlay, bg
from core.buttons import menu_frame, buttons
from core.sounds import background_audio
from core.actions import transition, return_to_menu
from core.phone import normal_phone, hover_phone


def menu():
    screen.blit(bg["main"], (0, 0))
    buttons["logo"].blit(screen, (110, -10))
    buttons["ramka"].blit(screen, (70, 300))

    buttons["start"].blit(screen, (170, 430))
    buttons["info"].blit(screen, (170, 520))
    buttons["exit"].blit(screen, (170, 610))


def info():
    menu_fx.draw_about(
        screen,
        bg["zero_floor"],
        menu_frame,
        buttons["return"],
        menu_title_font,
        menu_text_font
    )


def pause():
    menu_fx.draw_pause(
        screen,
        game.pause_background,
        pause_overlay,
        menu_frame,
        buttons,
        menu_title_font,
        menu_text_font
    )


def resume_game():
    pause_time = pygame.time.get_ticks() - game.pause_start
    game.call_start += pause_time
    game.jumpscare_start += pause_time
    game.idle_last_update += pause_time
    game.kid_last_update += pause_time
    game.kid_crying_last_update += pause_time
    game.mouth_timer += pause_time
    game.scene_start += pause_time
    game.mirror_time += pause_time
    subtitle_fx.shift_time(pause_time)

    game.scene = game.paused_scene
    game.paused_scene = None
    game.pause_start = 0
    game.pause_background = None
    pygame.mixer.unpause()


def press_escape():
    if game.scene == "pause":
        resume_game()
    elif game.scene == "info":
        close_info()
    elif game.scene != "menu":
        game.paused_scene = game.scene
        game.pause_background = screen.copy()
        game.pause_start = pygame.time.get_ticks()
        pygame.mixer.pause()
        game.scene = "pause"


def close_info():
    background_audio["sololift"].stop()
    background_audio["menu"].play(-1)
    game.scene = "menu"


def pause_events(event):
    if buttons["pause_continue"].click(event):
        resume_game()
    elif buttons["pause_menu"].click(event):
        pygame.mixer.unpause()
        return_to_menu()
        game.paused_scene = None
        game.pause_background = None
        game.pause_start = 0


def info_events(event):
    if buttons["return"].click(event):
        close_info()


def menu_events(event):
    if buttons["start"].click(event):
        game.call_step = 0
        game.second_call_step = 0
        game.floor = 0
        game.mistakes = 0
        game.man_clicks = 0
        game.kid_clicks = 0
        game.ball_confirm_open = False
        game.phone_visible = False
        game.window_clicked = False
        game.keeper_clicks = 0
        game.lantern_first = random.choice(("mirror", "keeper"))
        game.att_after_phrase = False
        game.att_playing = False
        game.mouth_open = False
        game.idle_index = 0
        game.kid_idle_index = 0
        game.kid_crying_index = 0
        buttons["phone"].image = normal_phone
        buttons["phone"].hover_image = hover_phone
        transition()

        background_audio["menu"].stop()
        background_audio["phone"].play(-1)
        game.call_start = pygame.time.get_ticks()
        game.scene = "first_scene"

    elif buttons["exit"].click(event):
        game.running = False

    elif buttons["info"].click(event):
        background_audio["menu"].stop()
        background_audio["sololift"].play(-1)
        game.scene = "info"
