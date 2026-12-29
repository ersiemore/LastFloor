import pygame
import interaction_fx
import subtitle_fx
import game
from core.window import screen
from core.images import (
    broken_balloon, broken_hand, hover_hint_font, bg, elevator_panel, eyelid, fade,
    confirm_title_font
)
from core.buttons import buttons
from core.sounds import (
    story_channel, background_audio, kid_channel, man_channel, female_kid_voice,
    monster_voice
)
from core.characters import (
    kid_idle_delay, idle_frames_kid, kid_crying_delay, crying_frames_kid,
    kid_hitbox, kid_character_glows, kid_position, balloon_glows
)
from core.actions import arrive, slide_doors, next_scene, transition
from core.phone import draw_phone, start_phone_call
from scenes.endings import start_bad_end

second_floor_scenes = (
    "2_floor_transition", "2_floor", "crying_kid", "brokenlift2", "give_ball",
    "brokenlift3", "2_floor_close", "safe_floor_exit"
)


def second_floor_transition():
    screen.blit(bg["zero_floor"], (0, 0))
    elevator_panel.blit(screen, 2)
    draw_phone()


def second_floor():
    screen.blit(bg["2flooropen"], (0, 0))

    now = pygame.time.get_ticks()

    if now - game.kid_last_update >= kid_idle_delay:
        game.kid_idle_index = (game.kid_idle_index + 1) % len(idle_frames_kid)
        game.kid_last_update = now

    character_image = idle_frames_kid[game.kid_idle_index]
    character_rect = character_image.get_rect(
        midbottom=(970, 930)
    )

    screen.blit(character_image, character_rect)

    if game.kid_clicks < 3 and not kid_channel.get_busy():
        interaction_fx.draw_character_hint(
            screen,
            kid_hitbox,
            character_image,
            character_rect,
            kid_character_glows[game.kid_idle_index],
            "НАЖМИ, ЧТОБЫ ПОГОВОРИТЬ",
            hover_hint_font
        )

    elif game.kid_clicks >= 3 and not kid_channel.get_busy():
        if game.ball_confirm_open:
            interaction_fx.draw_balloon_confirmation(
                screen, fade, buttons, hover_hint_font, confirm_title_font
            )
        else:
            interaction_fx.draw_balloon_hint(
                screen,
                character_rect,
                balloon_glows[game.kid_idle_index],
                "ЛОПНУТЬ ШАРИК",
                hover_hint_font
            )
            buttons["close_doors"].blit(screen, (1500, 900))

    arrive(bg["2floorclose"], 350)


def crying_kid():
    now = pygame.time.get_ticks()

    if game.att_after_phrase and not kid_channel.get_busy():
        subtitle_fx.play_voice(story_channel, background_audio["att"], "att", "ГОЛОС")
        game.att_after_phrase = False
        game.att_playing = True

    elif game.att_playing and not story_channel.get_busy():
        subtitle_fx.play_voice(story_channel, background_audio["udar"], "udar", "ГОЛОС")
        game.att_playing = False
        game.scene = "brokenlift2"
        game.scene_start = now
        subtitle_fx.play_voice(
            kid_channel, female_kid_voice["audio7"], "kid7", "ДЕВОЧКА",
            loops=-1, show_subtitles=False
        )
        subtitle_fx.play_voice(man_channel, monster_voice["audio7"], "monstr", "ЧУДОВИЩЕ")
        broken_lift()
        return

    screen.blit(bg["2flooropen"], (0, 0))

    if now - game.scene_start < 700:
        screen.blit(eyelid, (0, 0))
        return

    if now - game.kid_crying_last_update >= kid_crying_delay:
        game.kid_crying_index = (game.kid_crying_index + 1) % len(crying_frames_kid)
        game.kid_crying_last_update = now

    character_image = crying_frames_kid[game.kid_crying_index]
    character_rect = character_image.get_rect(
        midbottom=(960, 910)
    )

    screen.blit(character_image, character_rect)


def broken_lift():
    screen.blit(bg["2floorbroken"], (0, 0))

    now = pygame.time.get_ticks()

    if now - game.kid_crying_last_update >= kid_crying_delay:
        game.kid_crying_index = (game.kid_crying_index + 1) % len(crying_frames_kid)
        game.kid_crying_last_update = now

    character_image = crying_frames_kid[game.kid_crying_index]
    character_rect = character_image.get_rect(
        midbottom=(960, 910)
    )

    screen.blit(character_image, character_rect)

    part = min((now - game.scene_start) / 900, 1)
    hand_rect = broken_hand.get_rect(midtop=(860, -30 - int(780 * (1 - part))))
    screen.blit(broken_balloon, hand_rect)
    screen.blit(broken_hand, hand_rect)

    if not man_channel.get_busy():
        buttons["give_ball"].blit(screen, (1450, 900))


def give_ball():
    elapsed = pygame.time.get_ticks() - game.scene_start

    if elapsed < 200 or 300 <= elapsed < 450:
        screen.blit(bg["2floorbroken"], (0, 0))
        character_image = crying_frames_kid[game.kid_crying_index]
        screen.blit(character_image, character_image.get_rect(midbottom=(960, 910)))
        screen.blit(broken_balloon, (610, -30))
        screen.blit(broken_hand, (610, -30))
    else:
        screen.blit(eyelid, (0, 0))

    if elapsed >= 1150:
        next_scene("brokenlift3")


def broken_lift_after_give():
    screen.blit(bg["2floorbroken"], (0, 0))

    now = pygame.time.get_ticks()

    if now - game.kid_last_update >= kid_idle_delay:
        game.kid_idle_index = (game.kid_idle_index + 1) % len(idle_frames_kid)
        game.kid_last_update = now

    character_image = idle_frames_kid[game.kid_idle_index]
    character_rect = character_image.get_rect(
        midbottom=(970, 930)
    )

    screen.blit(character_image, character_rect)

    part = min(max((now - game.scene_start - 500) / 1100, 0), 1)
    screen.blit(broken_hand, (610, -30 - int(780 * part)))

    if now - game.scene_start >= 3000:
        transition()
        start_phone_call("third_call")


def second_floor_close():
    screen.blit(bg["2flooropen"], (0, 0))

    character_image = idle_frames_kid[game.kid_idle_index]
    screen.blit(character_image, character_image.get_rect(midbottom=kid_position))

    if slide_doors(bg["2floorclose"]):
        next_scene("safe_floor_exit")


def safe_floor_exit():
    elapsed = pygame.time.get_ticks() - game.scene_start

    screen.blit(bg["2floorclose"], (0, 0))
    interaction_fx.draw_safe_floor_exit(screen, hover_hint_font, elapsed >= 700)

    if elapsed >= 3500:
        start_phone_call("third_call")


def draw_second_floor():
    if game.scene == "2_floor_transition":
        second_floor_transition()

    elif game.floor == 2 and game.scene == "2_floor":
        second_floor()

    elif game.scene == "crying_kid":
        crying_kid()

    elif game.scene == "2_floor_close":
        second_floor_close()

    elif game.scene == "safe_floor_exit":
        safe_floor_exit()

    elif game.scene == "brokenlift2":
        broken_lift()

    elif game.scene == "give_ball":
        give_ball()

    elif game.scene == "brokenlift3":
        broken_lift_after_give()


def second_floor_events(event):
    if game.scene == "2_floor_transition":
        if elevator_panel.click(event, 2):
            background_audio["sololift"].stop()
            game.floor = 2
            background_audio["sololift"].play(-1)
            next_scene("2_floor")

    elif game.scene == "2_floor":
        if game.ball_confirm_open:
            if buttons["confirm_pop"].click(event):
                game.ball_confirm_open = False
                game.mistakes += 1
                game.att_after_phrase = True
                game.att_playing = False
                story_channel.stop()
                background_audio["explosion"].play()

                if game.mistakes >= 3:
                    start_bad_end()
                    return

                subtitle_fx.play_voice(kid_channel, female_kid_voice["audio4"], "crying", "ДЕВОЧКА")
                game.kid_crying_index = 0
                game.kid_crying_last_update = pygame.time.get_ticks()
                next_scene("crying_kid")

            elif buttons["cancel_pop"].click(event):
                game.ball_confirm_open = False

        elif game.kid_clicks >= 3 and not kid_channel.get_busy():
            if buttons["close_doors"].click(event):
                next_scene("2_floor_close")

            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and interaction_fx.is_over_image(
                balloon_glows[game.kid_idle_index],
                balloon_glows[game.kid_idle_index].get_rect(midbottom=kid_position),
                event.pos
            ):
                game.ball_confirm_open = True

        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and not kid_channel.get_busy():
            if game.kid_clicks < 3 and kid_hitbox.collidepoint(event.pos):
                game.kid_clicks += 1

                if game.kid_clicks == 1:
                    subtitle_fx.play_voice(kid_channel, female_kid_voice["audio1"], "firstkid", "ДЕВОЧКА")
                elif game.kid_clicks == 2:
                    subtitle_fx.play_voice(kid_channel, female_kid_voice["audio2"], "secondkid", "ДЕВОЧКА")
                elif game.kid_clicks == 3:
                    subtitle_fx.play_voice(kid_channel, female_kid_voice["audio3"], "threekid", "ДЕВОЧКА")

    elif game.scene == "brokenlift2":
        if not man_channel.get_busy() and buttons["give_ball"].click(event):
            kid_channel.stop()
            man_channel.stop()
            background_audio["off"].play()
            game.kid_idle_index = 0
            game.kid_last_update = pygame.time.get_ticks()
            next_scene("give_ball")
