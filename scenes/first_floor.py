import pygame
import interaction_fx
import subtitle_fx
import game
from core.window import screen
from core.images import bg, hover_hint_font
from core.buttons import buttons
from core.sounds import man_channel, background_audio, voice_channel, man_voice
from core.characters import (
    idle_delay, idle_frames, man_position, first_man_hitbox, man_character_glows
)
from core.actions import arrive, slide_doors, transition, next_scene
from core.phone import start_phone_call, phone_scene, answer_phone, draw_question

first_floor_scenes = (
    "1_floor", "man_closeup", "1_floor_close", "question_call", "question",
    "question_answer"
)


def first_floor():
    screen.blit(bg["openelv"], (0, 0))

    now = pygame.time.get_ticks()

    if now - game.idle_last_update >= idle_delay:
        game.idle_index = (game.idle_index + 1) % len(idle_frames)
        game.idle_last_update = now

    character_image = idle_frames[game.idle_index]
    character_rect = character_image.get_rect(
        midbottom=man_position
    )

    screen.blit(character_image, character_rect)

    if game.man_clicks < 3 and not man_channel.get_busy():
        interaction_fx.draw_character_hint(
            screen,
            first_man_hitbox,
            character_image,
            character_rect,
            man_character_glows[game.idle_index],
            "ПОСМОТРЕТЬ НА НЕГО" if game.man_clicks == 1 else "НАЖМИ, ЧТОБЫ ПОГОВОРИТЬ",
            hover_hint_font
        )

    if game.man_clicks >= 3 and not man_channel.get_busy():
        buttons["choose1"].blit(screen, (1500, 800))
        buttons["choose2"].blit(screen, (1500, 900))

    arrive(bg["zero_floor"])


def man_closeup():
    now = pygame.time.get_ticks()

    if man_channel.get_busy():
        if now - game.mouth_timer >= 120:
            game.mouth_open = not game.mouth_open
            game.mouth_timer = now
    else:
        background_audio["dzin"].play()
        transition()
        game.mouth_open = False
        start_question_call()
        return

    if game.mouth_open:
        screen.blit(bg["open_mouth"], (0, 0))
    else:
        screen.blit(bg["close_mouth"], (0, 0))


def start_question_call():
    start_phone_call("question_call")


def first_floor_close():
    screen.blit(bg["openelv"], (0, 0))

    character_image = idle_frames[game.idle_index]
    screen.blit(character_image, character_image.get_rect(midbottom=man_position))

    if slide_doors(bg["zero_floor"]):
        start_question_call()


def question_answer():
    phone_scene("zero_floor")

    if pygame.time.get_ticks() - game.scene_start >= 1800 and not voice_channel.get_busy():
        next_scene("2_floor_transition")


def draw_first_floor():
    if game.floor == 1 and game.scene == "1_floor":
        first_floor()

    elif game.scene == "man_closeup":
        man_closeup()

    elif game.scene == "1_floor_close":
        first_floor_close()

    elif game.scene == "question_call":
        phone_scene("zero_floor")

    elif game.scene == "question":
        draw_question("answer1", "answer2")

    elif game.scene == "question_answer":
        question_answer()


def first_floor_events(event):
    if game.scene == "1_floor":
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and not man_channel.get_busy():
            if game.man_clicks < 3 and first_man_hitbox.collidepoint(event.pos):
                game.man_clicks += 1

                if game.man_clicks == 1:
                    subtitle_fx.play_voice(man_channel, man_voice["audio1"], "audioman", "МУЖЧИНА")
                elif game.man_clicks == 2:
                    subtitle_fx.play_voice(man_channel, man_voice["audio2"], "audioman2", "МУЖЧИНА")
                elif game.man_clicks == 3:
                    subtitle_fx.play_voice(man_channel, man_voice["audio3"], "audioman3", "МУЖЧИНА")

        if game.man_clicks >= 3 and not man_channel.get_busy():
            if buttons["choose1"].click(event):
                game.mistakes += 1
                subtitle_fx.play_voice(man_channel, man_voice["audio4"], "audioman4", "МУЖЧИНА")
                game.mouth_open = False
                game.mouth_timer = pygame.time.get_ticks()
                game.scene = "man_closeup"

            elif buttons["choose2"].click(event):
                next_scene("1_floor_close")

    elif game.scene == "question_call":
        if buttons["phone"].click(event):
            answer_phone("question", "call_man", "call_man")

    elif game.scene == "question":
        if buttons["answer1"].click(event):
            answer_phone("question_answer", "call_right", "call_right")

        elif buttons["answer2"].click(event):
            game.mistakes += 1
            answer_phone("question_answer", "call_wrong", "call_wrong")
