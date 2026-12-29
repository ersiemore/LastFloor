import pygame
import subtitle_fx
import game
from core.window import screen
from core.images import bg
from core.buttons import buttons
from core.sounds import voice_channel, anonim_voice, background_audio
from core.actions import next_scene

PHONE_POSITION = (816, 516)

phone_frames = {}
for frame in ("ring_0", "ring_1", "active", "wave4", "wave8", "off"):
    image = pygame.image.load(f"icons/receiver/{frame}.png").convert_alpha()
    phone_frames[frame] = pygame.transform.scale_by(image, 6)

phone_body = pygame.Rect(54, 18, 186, 336)
normal_phone = phone_frames["ring_0"].subsurface(phone_body)
hover_phone = phone_frames["ring_1"].subsurface(phone_body)
white_phone = phone_frames["active"].subsurface(phone_body)
phone_sample = None
phone_audio = None


def phone_wave():
    global phone_sample, phone_audio

    sound = voice_channel.get_sound()
    track = subtitle_fx.active_subtitles.get(id(voice_channel))

    if sound is None or track is None:
        return "wave4"

    if sound is not phone_sample:
        phone_sample = sound
        phone_audio = memoryview(sound.get_raw()).cast("h")

    rate, _, channels = pygame.mixer.get_init()
    elapsed = max(0, pygame.time.get_ticks() - track["start"])
    start = (elapsed // 80) * rate * 80 // 1000 * channels
    samples = phone_audio[start:start + rate * channels * 80 // 1000:channels * 8]
    peak = max((abs(value) for value in samples), default=0)

    if peak > 11500:
        return "active"
    elif peak > 2800:
        return "wave8"
    return "wave4"


def draw_phone():
    phone = buttons["phone"]
    now = pygame.time.get_ticks()
    x, y = PHONE_POSITION

    if game.scene in ("first_scene", "zero_floor", "question_call", "third_call", "mirror_call", "last_call"):
        pulse = (now - game.call_start) % 1600
        if pulse < 180 or 320 <= pulse < 500:
            x += 6 if pulse // 60 % 2 else -6
        y += max(0, 94 - (now - game.call_start) // 4) * 6
        phone.rect.center = phone_body.move(x, y).center
        phone.visible = True
        phone.hovered = phone.get_hitbox().collidepoint(pygame.mouse.get_pos())
        state = "ring_1" if pulse < 500 or phone.hovered else "ring_0"
    elif game.scene == "question_answer" and not voice_channel.get_busy():
        state = "off"
    elif game.scene in ("2_floor_transition", "3_floor_transition", "mirror_answer") or game.second_call_step == 4 and game.scene == "second_call":
        state = "off"
        y += min(94, max(0, (now - game.scene_start - 300) // 5)) * 6
    else:
        state = phone_wave()
        y += (0, 6, 12, 6)[(now - game.call_start) // 420 % 4]

    screen.blit(phone_frames[state], (x, y))


def phone_scene(background):
    screen.blit(bg[background], (0, 0))
    draw_phone()


def draw_question(first, second):
    screen.blit(bg["zero_floor"], (0, 0))

    draw_phone()
    if not voice_channel.get_busy():
        buttons[first].blit(screen, (1260, 720))
        buttons[second].blit(screen, (1260, 860))


def start_phone_call(name):
    game.call_start = pygame.time.get_ticks()
    background_audio["sololift"].stop()
    background_audio["sololift"].play(-1)
    background_audio["phone"].stop()
    background_audio["phone"].play(-1)
    buttons["phone"].image = normal_phone
    buttons["phone"].hover_image = hover_phone
    next_scene(name)


def answer_phone(name, voice, subtitle_key):
    background_audio["phone"].stop()
    buttons["phone"].image = white_phone
    buttons["phone"].hover_image = white_phone
    next_scene(name)
    subtitle_fx.play_voice(voice_channel, anonim_voice[voice], subtitle_key, "НЕИЗВЕСТНАЯ")
