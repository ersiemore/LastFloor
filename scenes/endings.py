import pygame
import interaction_fx
import subtitle_fx
import menu_fx
import game
from core.window import WIDTH, screen, HEIGHT
from core.images import (
    credits_overlay, menu_title_font, menu_text_font, end_overlay, eyelid, bg,
    sealed_breach, fade, elevator_panel, confirm_title_font, hover_hint_font,
    morning_steps, sealed_cabins, breach_steps
)
from core.buttons import buttons
from core.sounds import (
    story_channel, voice_channel, kid_channel, man_channel, background_audio,
    mother_voice, anonim_voice
)
from core.actions import transition, next_scene, slide_doors, return_to_menu
from core.phone import phone_scene, answer_phone

sealed_floors = (3, 2, 1)
endings_scenes = (
    "last_call", "last_voice", "wake_up", "good_end", "bad_entry", "bad_whisper",
    "sealed_lift", "sealed_open", "bad_end"
)


def last_voice():
    phone_scene("zero_floor")

    if not voice_channel.get_busy():
        background_audio["sololift"].stop()
        background_audio["dzin"].play()
        transition()
        game.wake_step = 0
        next_scene("wake_up")


def draw_eyelids(opened):
    if opened >= 1:
        return

    for x in range(0, WIDTH, 20):
        curve = 1 - ((x + 10 - 960) / 1300) ** 2
        height = max(540 - int(opened * 1250 * curve) // 20 * 20, 0)
        screen.blit(eyelid, (x, 0), (x, 0, 20, height))
        screen.blit(eyelid, (x, HEIGHT - height), (x, 0, 20, height))


def wake_up():
    elapsed = pygame.time.get_ticks() - game.scene_start

    moments = (
        (0, 0), (2600, 0), (3300, 0.12), (3800, 0), (4900, 0),
        (5800, 0.28), (6300, 0.06), (7000, 0.06), (9000, 1)
    )
    opened = 1

    for number in range(len(moments) - 1):
        start, before = moments[number]
        end, after = moments[number + 1]

        if start <= elapsed < end:
            opened = before + (after - before) * (elapsed - start) / (end - start)

    if elapsed < 4900:
        screen.blit(morning_steps[0], (0, 0))
    elif elapsed < 7000:
        screen.blit(morning_steps[1], (0, 0))
    elif elapsed < 8600:
        screen.blit(morning_steps[2], (0, 0))
    else:
        screen.blit(morning_steps[3], (0, 0))

    draw_eyelids(opened)

    if game.wake_step == 0 and elapsed >= 1000:
        subtitle_fx.play_voice(voice_channel, mother_voice["audio1"], "mama1", "МАМА")
        game.wake_step = 1

    elif game.wake_step == 1 and elapsed >= 7000 and not voice_channel.get_busy():
        subtitle_fx.play_voice(voice_channel, mother_voice["audio2"], "mama2", "МАМА")
        game.wake_step = 2

    elif game.wake_step == 2 and not voice_channel.get_busy():
        subtitle_fx.play_voice(voice_channel, mother_voice["audio3"], "mama3", "МАМА")
        game.wake_step = 3

    elif game.wake_step == 3 and elapsed >= 12000 and not voice_channel.get_busy():
        transition()
        background_audio["menu"].play(-1)
        next_scene("good_end")


def good_end():
    elapsed = pygame.time.get_ticks() - game.scene_start

    screen.blit(bg["courtyard"], (0, 0))
    screen.blit(credits_overlay, (0, 0))
    menu_fx.draw_credits(screen, elapsed, menu_title_font, menu_text_font)

    if elapsed >= 4000:
        buttons["safe_return"].blit(screen, (1560, 960))


def start_bad_end():
    kid_channel.stop()
    man_channel.stop()
    voice_channel.stop()
    background_audio["phone"].stop()
    background_audio["sololift"].stop()
    transition()
    subtitle_fx.play_voice(story_channel, background_audio["break_door"], "выломал", "ГОЛОС")
    background_audio["udar"].play()
    next_scene("bad_entry")


def bad_entry():
    elapsed = pygame.time.get_ticks() - game.scene_start

    if elapsed < 450:
        screen.blit(bg["zero_floor"], (elapsed // 50 % 3 * 10 - 10, elapsed // 50 % 2 * 8))
    elif elapsed < 1500:
        screen.blit(breach_steps[0], (0, 0))
    elif elapsed < 2100:
        screen.blit(breach_steps[1], (0, 0))
    elif elapsed < 2700:
        screen.blit(breach_steps[2], (0, 0))
    else:
        story_channel.stop()
        background_audio["udar"].stop()
        background_audio["breath"].play(-1)
        game.mouth_open = False
        game.mouth_timer = pygame.time.get_ticks()
        next_scene("bad_whisper")
        subtitle_fx.play_voice(voice_channel, anonim_voice["dream"], "dream", "НЕИЗВЕСТНАЯ")
        screen.blit(bg["close_mouth_anonim_near"], (0, 0))


def bad_whisper():
    now = pygame.time.get_ticks()
    elapsed = (now - game.scene_start) / 1000

    if now - game.mouth_timer >= 120:
        game.mouth_open = not game.mouth_open
        game.mouth_timer = now

    speaking = elapsed < 0.9 or 2.05 <= elapsed < 3 or 3.55 <= elapsed < 5.2

    if game.mouth_open and speaking:
        screen.blit(bg["open_mouth_anonim_near"], (0, 0))
    else:
        screen.blit(bg["close_mouth_anonim_near"], (0, 0))

    if not voice_channel.get_busy():
        background_audio["breath"].stop()
        transition()
        background_audio["sololift"].play(-1)
        game.sealed_step = 0
        next_scene("sealed_lift")


def sealed_lift():
    screen.blit(bg["zero_floor"], (0, 0))

    if pygame.time.get_ticks() - game.scene_start >= 1200 and not voice_channel.get_busy():
        elevator_panel.blit(screen, sealed_floors[game.sealed_step])


def sealed_open():
    elapsed = pygame.time.get_ticks() - game.scene_start

    if game.sealed_step < 2:
        screen.blit(sealed_cabins[game.sealed_step], (0, 0))

        if elapsed < 2800:
            slide_doors(bg["zero_floor"], opening=True)
        elif slide_doors(bg["zero_floor"], start=2800):
            game.sealed_step += 1
            next_scene("sealed_lift")

            if game.sealed_step == 1:
                subtitle_fx.play_voice(voice_channel, anonim_voice["audio3"], "three", "НЕИЗВЕСТНАЯ")
            else:
                subtitle_fx.play_voice(voice_channel, anonim_voice["audio7"], "зря", "НЕИЗВЕСТНАЯ")
        return

    if elapsed < 2600:
        number = 0
    elif elapsed < 3400:
        number = 1
    elif elapsed < 4000:
        number = 2
    else:
        number = 3

    screen.blit(sealed_breach[number], (0, 0))

    if elapsed < 800:
        slide_doors(bg["zero_floor"], opening=True)

    if elapsed >= 4400:
        background_audio["sololift"].stop()
        background_audio["udar"].play()
        subtitle_fx.play_voice(voice_channel, anonim_voice["audio5"], "five", "НЕИЗВЕСТНАЯ")
        next_scene("bad_end")


def bad_end():
    elapsed = pygame.time.get_ticks() - game.scene_start

    if elapsed < 1800:
        screen.blit(fade, (0, 0))
        return

    screen.blit(bg["zero_floor"], (0, 0))
    elevator_panel.blit(screen)
    screen.blit(end_overlay, (0, 0))

    if elapsed >= 3500:
        interaction_fx.draw_end_text(
            screen, "ЛИФТ НИКОГО НЕ ОТПУСКАЕТ", "За каждой дверью теперь только лифт.",
            confirm_title_font, hover_hint_font
        )

    if elapsed >= 5000:
        buttons["safe_return"].blit(screen, (810, 960))


def draw_endings():
    if game.scene == "last_call":
        phone_scene("zero_floor")

    elif game.scene == "last_voice":
        last_voice()

    elif game.scene == "bad_entry":
        bad_entry()

    elif game.scene == "bad_whisper":
        bad_whisper()

    elif game.scene == "bad_end":
        bad_end()

    elif game.scene == "sealed_lift":
        sealed_lift()

    elif game.scene == "sealed_open":
        sealed_open()

    elif game.scene == "wake_up":
        wake_up()

    elif game.scene == "good_end":
        good_end()


def endings_events(event):
    if game.scene == "sealed_lift":
        if elevator_panel.click(event, sealed_floors[game.sealed_step]):
            next_scene("sealed_open")

    elif game.scene == "last_call":
        if buttons["phone"].click(event):
            answer_phone("last_voice", "call_exit", "call_exit")

    elif game.scene in ("good_end", "bad_end"):
        if buttons["safe_return"].click(event):
            return_to_menu()
