import pygame
import interaction_fx
import subtitle_fx
import game
from core.window import screen
from core.images import bg, elevator_panel, hover_hint_font
from core.buttons import buttons
from core.sounds import voice_channel, man_channel, background_audio, keeper_voice
from core.characters import (
    keeper_rect, mirror_rect, mirror_frames, keeper_shadow, keeper_frames,
    keeper_hitbox, keeper_glows
)
from core.actions import arrive, slide_doors, next_scene
from core.phone import phone_scene, draw_phone, start_phone_call, answer_phone, draw_question
from scenes.endings import start_bad_end

third_floor_scenes = (
    "third_call", "third_voice", "3_floor_transition", "3_floor", "3_floor_close",
    "mirror_call", "mirror_question", "mirror_answer"
)


def third_voice():
    phone_scene("2floorclose")

    if not voice_channel.get_busy():
        next_scene("3_floor_transition")


def third_floor_transition():
    screen.blit(bg["2floorclose"], (0, 0))
    elevator_panel.blit(screen, 3)
    draw_phone()


def draw_keeper(keeper_number, mirror_number):
    screen.blit(bg["3flooropen"], (0, 0))

    screen.set_clip(mirror_rect)
    reflection = mirror_frames[mirror_number]
    screen.blit(reflection, reflection.get_rect(midbottom=(1059, 666)))
    screen.set_clip(None)

    screen.blit(keeper_shadow, (696, 798), (30, 0, 246, 36))
    screen.blit(keeper_frames[keeper_number], keeper_rect)

    return keeper_rect


def third_floor():
    now = pygame.time.get_ticks()

    if game.keeper_clicks < 3 or man_channel.get_busy():
        game.mirror_time = now

    elapsed = now - game.mirror_time
    early = min(max((elapsed - 100) // 250, 0), 3)
    late = min(max((elapsed - 1600) // 250, 0), 3)

    if game.lantern_first == "mirror":
        mirror_number = early
        keeper_number = late
    else:
        mirror_number = late
        keeper_number = early

    if game.keeper_clicks < 3 or man_channel.get_busy():
        if (now - game.scene_start) % 3000 >= 1700:
            keeper_number = 4
            mirror_number = 4
    character_rect = draw_keeper(keeper_number, mirror_number)

    if game.keeper_clicks < 3 and not man_channel.get_busy():
        interaction_fx.draw_character_hint(
            screen,
            keeper_hitbox,
            keeper_frames[keeper_number],
            character_rect,
            keeper_glows[keeper_number],
            "НАЖМИ, ЧТОБЫ ПОГОВОРИТЬ",
            hover_hint_font
        )

    arrive(bg["zero_floor"], 350)

    if elapsed >= 4000:
        background_audio["dzin"].play()
        next_scene("3_floor_close")


def third_floor_close():
    draw_keeper(3, 3)

    if slide_doors(bg["zero_floor"]):
        start_phone_call("mirror_call")


def mirror_answer():
    screen.blit(bg["zero_floor"], (0, 0))
    draw_phone()

    if pygame.time.get_ticks() - game.scene_start >= 2000:
        start_phone_call("last_call")


def draw_third_floor():
    if game.scene == "third_call":
        phone_scene("2floorclose")

    elif game.scene == "third_voice":
        third_voice()

    elif game.scene == "3_floor_transition":
        third_floor_transition()

    elif game.floor == 3 and game.scene == "3_floor":
        third_floor()

    elif game.scene == "3_floor_close":
        third_floor_close()

    elif game.scene == "mirror_call":
        phone_scene("zero_floor")

    elif game.scene == "mirror_question":
        draw_question("mirror", "keeper")

    elif game.scene == "mirror_answer":
        mirror_answer()


def third_floor_events(event):
    if game.scene == "third_call":
        if buttons["phone"].click(event):
            answer_phone("third_voice", "call_three", "call_three")

    elif game.scene == "3_floor_transition":
        if elevator_panel.click(event, 3):
            background_audio["sololift"].stop()
            game.floor = 3
            background_audio["sololift"].play(-1)
            next_scene("3_floor")

    elif game.scene == "3_floor":
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and not man_channel.get_busy():
            if game.keeper_clicks < 3 and keeper_hitbox.collidepoint(event.pos):
                game.keeper_clicks += 1

                if game.keeper_clicks == 1:
                    subtitle_fx.play_voice(man_channel, keeper_voice["audio1"], "keeper1", "СМОТРИТЕЛЬ")
                elif game.keeper_clicks == 2:
                    subtitle_fx.play_voice(man_channel, keeper_voice["audio2"], "keeper2", "СМОТРИТЕЛЬ")
                elif game.keeper_clicks == 3:
                    subtitle_fx.play_voice(man_channel, keeper_voice["audio3"], "keeper3", "СМОТРИТЕЛЬ")

    elif game.scene == "mirror_call":
        if buttons["phone"].click(event):
            answer_phone("mirror_question", "call_mirror", "call_mirror")

    elif game.scene == "mirror_question":
        answer = ""
        if buttons["mirror"].click(event):
            answer = "mirror"
        elif buttons["keeper"].click(event):
            answer = "keeper"

        if answer and answer != game.lantern_first:
            game.mistakes += 1

            if game.mistakes >= 3:
                start_bad_end()
            else:
                next_scene("mirror_answer")

        elif answer:
            next_scene("mirror_answer")
