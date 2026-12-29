import os
import random
from pathlib import Path

os.chdir(Path(__file__).resolve().parent)

from imagebutton import ImageButton, ElevatorPanel
import pygame
import background_fx
import interaction_fx
import subtitle_fx
import menu_fx


pygame.init()
try:
    pygame.mixer.init()
except pygame.error:
    os.environ["SDL_AUDIODRIVER"] = "dummy"
    pygame.mixer.init()
pygame.mixer.set_num_channels(16)
pygame.mixer.set_reserved(5)
clock = pygame.time.Clock()

WIDTH = 1920
HEIGHT = 1080
FPS = 60

PHONE_POSITION = (816, 516)

RAIN_AREA = pygame.Rect(225, 0, 142, 420)
dt = 1 / FPS


call_step = 0

second_call_step = 0

mistakes = 0
floor = 0
scene = "menu"

screen = pygame.display.set_mode(
    (WIDTH, HEIGHT), pygame.SCALED | pygame.FULLSCREEN
)
pygame.display.set_caption("Last Floor")

rain_drops = background_fx.create_rain(RAIN_AREA, count=8)
interaction_fx.load_panels()
subtitle_fx.load_panels()


phone_visible = False
call_start = pygame.time.get_ticks()



bg = {
    "main": pygame.image.load("backgrounds/startmenu.png").convert(),
    "firstscene": background_fx.load_room("backgrounds/bedroom_dry.png", (WIDTH, HEIGHT)),
    "coridor": pygame.image.load("backgrounds/coridor_light.png").convert(),
    "elevator": background_fx.load_room("backgrounds/bedroom_lift_dry.png", (WIDTH, HEIGHT)),
    "entrance": pygame.image.load("backgrounds/entrance_light.png").convert(),
    "zero_floor": pygame.image.load("backgrounds/elevator.png").convert(),
    "openelv": pygame.image.load("backgrounds/lift_floor1.png").convert(),
    "jumpscare": pygame.image.load("backgrounds/jumpscare.png").convert(),
    "close_mouth": pygame.image.load("backgrounds/man1.png").convert(),
    "open_mouth": pygame.image.load("backgrounds/man2.png").convert(),
    "scoop": pygame.image.load("backgrounds/scoop.png").convert(),
    "close_mouth_anonim": pygame.image.load("backgrounds/closemouth.png").convert(),
    "open_mouth_anonim": pygame.image.load("backgrounds/openmouth.png").convert(),
    "2flooropen": pygame.image.load("backgrounds/lift_floor2.png").convert(),
    "2floorclose": pygame.image.load("backgrounds/2floorclose.png").convert(),
    "2floorbroken": pygame.image.load("backgrounds/brokenlift.png").convert_alpha(),
    "first_return": pygame.image.load("backgrounds/firstreturn.png").convert(),
    "3flooropen": pygame.image.load("backgrounds/lift_floor3.png").convert(),
    "lift_breach": background_fx.load_room("backgrounds/lift_breach.png", (WIDTH, HEIGHT)),
    "morning": background_fx.load_room("backgrounds/morning.png", (WIDTH, HEIGHT)),
    "courtyard": background_fx.load_room("backgrounds/courtyard.png", (WIDTH, HEIGHT))
}

for name in ("close_mouth_anonim", "open_mouth_anonim"):
    bg[name + "_near"] = pygame.transform.scale(
        bg[name].subsurface((360, 190, 560, 315)), (WIDTH, HEIGHT)
    )
    bg[name] = pygame.transform.scale(bg[name], (WIDTH, HEIGHT))

elevator_panel = ElevatorPanel()
for name in (
    "zero_floor", "openelv", "2flooropen", "2floorclose",
    "2floorbroken", "3flooropen", "lift_breach"
):
    elevator_panel.blit(bg[name])

breach_steps = [
    pygame.transform.scale(
        bg["lift_breach"].subsurface(area), (WIDTH, HEIGHT)
    )
    for area in ((0, 0, 1920, 1080), (225, 11, 1470, 827), (409, 34, 1102, 620))
]

def cabin_inside(cabin):
    image = bg["openelv"].copy()
    inner = pygame.transform.scale(cabin, (1182, 665))
    image.blit(inner, (703, 185), (336, 0, 509, 665))
    return image


sealed_cabins = [cabin_inside(bg["zero_floor"])]
sealed_cabins.append(cabin_inside(sealed_cabins[0]))

sealed_breach = [breach_steps[0]]
for number in range(3):
    sealed_breach.insert(0, cabin_inside(sealed_breach[0]))

mother = pygame.image.load("sprites/mother/bedside.png").convert_alpha()
mother = pygame.transform.scale_by(mother, 6)
bg["morning"].blit(mother, (948, 102))

morning_steps = [
    pygame.transform.scale(
        pygame.transform.smoothscale(bg["morning"], size), (WIDTH, HEIGHT)
    )
    for size in ((48, 27), (120, 67), (240, 135))
]
morning_steps.append(bg["morning"])

font = pygame.font.Font("fonts/PixCyrillic.ttf", 64)
subtitle_font = pygame.font.Font("fonts/PixCyrillic.ttf", 48)
subtitle_name_font = pygame.font.Font("fonts/PixCyrillic.ttf", 32)
hover_hint_font = pygame.font.Font("fonts/PixCyrillic.ttf", 32)
confirm_title_font = pygame.font.Font("fonts/PixCyrillic.ttf", 48)
menu_title_font = pygame.font.Font("fonts/PixCyrillic.ttf", 64)
menu_text_font = pygame.font.Font("fonts/PixCyrillic.ttf", 32)

fonts = {
    "first": font.render("В следующий раз возьми трубку.", False, (255, 255, 255)),
    "second": subtitle_font.render("Нажмите R чтоб выйти в меню.", False, (185, 193, 202))
}

buttons = {
    "start": ImageButton(
        "buttons/normalbtn.png",
        "buttons/hoverbtn.png",
        text="Начать игру",
        sound="audio/click.mp3",
        size=(300, 80)
    ),

    "info": ImageButton(
        "buttons/normalbtn.png",
        "buttons/hoverbtn.png",
        text="Об игре",
        sound="audio/click.mp3",
        size=(300, 80)
    ),

    "exit": ImageButton(
        "buttons/normalbtn.png",
        "buttons/hoverbtn.png",
        text="Выход",
        sound="audio/click.mp3",
        size=(300, 80)
    ),

    "phone": ImageButton(
        "icons/normalphone.png",
        "icons/hoverphone.png",
        "",
        sound="audio/click.mp3",
        size=(300, 450)
    ),

    "sleep": ImageButton(
        "buttons/normalbtn.png",
        "buttons/hoverbtn.png",
        text="Остаться",
        sound="audio/click.mp3",
        size=(300, 80)

    ),

    "leave": ImageButton(
        "buttons/normalbtn.png",
        "buttons/hoverbtn.png",
        text="Выйти",
        sound="audio/click.mp3",
        size=(300, 80)
    ),

    "enter_elevator": ImageButton(
        "buttons/normalbtn.png",
        "buttons/hoverbtn.png",
        text="Войти в лифт",
        sound="audio/дзынь.mp3",
        size=(300, 80)
    ),

    "choose1": ImageButton(
        "buttons/normalbtn.png",
        "buttons/hoverbtn.png",
        text="Впустить",
        sound="audio/click.mp3",
        size=(300, 80)
    ),

    "choose2": ImageButton(
        "buttons/normalbtn.png",
        "buttons/hoverbtn.png",
        text="Закрыть двери",
        sound="audio/дзынь.mp3",
        size=(300, 80)
    ),

    "close_doors": ImageButton(
        "buttons/normalbtn.png",
        "buttons/hoverbtn.png",
        text="Закрыть двери",
        sound="audio/дзынь.mp3",
        size=(300, 80)
    ),

    "confirm_pop": ImageButton(
        "buttons/normalbtn.png",
        "buttons/hoverbtn.png",
        text="Да, лопнуть",
        sound="audio/click.mp3",
        size=(300, 80)
    ),

    "cancel_pop": ImageButton(
        "buttons/normalbtn.png",
        "buttons/hoverbtn.png",
        text="Нет, оставить",
        sound="audio/click.mp3",
        size=(300, 80)
    ),

    "safe_return": ImageButton(
        "buttons/normalbtn.png",
        "buttons/hoverbtn.png",
        text="В меню",
        sound="audio/click.mp3",
        size=(300, 80)
    ),

    "logo": ImageButton(
        "logo/logo.png",
        "logo/logo.png",
        size=(400, 300)
    ),

    "ramka": ImageButton(
        "icons/ramka.png",
        size=(500, 700)
    ),

    "return": ImageButton(
        "buttons/returnnormal.png",
        "buttons/returnhover.png",
        sound="audio/click.mp3",
        size=(100, 100)

    ),

    "pause_continue": ImageButton(
        "buttons/normalbtn.png",
        "buttons/hoverbtn.png",
        text="Продолжить",
        sound="audio/click.mp3",
        size=(400, 90),
        font_size=48
    ),

    "pause_menu": ImageButton(
        "buttons/normalbtn.png",
        "buttons/hoverbtn.png",
        text="В меню",
        sound="audio/click.mp3",
        size=(400, 90),
        font_size=48
    ),

    "give_ball": ImageButton(
        "buttons/normalbtn.png",
        "buttons/hoverbtn.png",
        text="Отдать шарик",
        sound="audio/click.mp3",
        size=(380, 100)
    ),

    "answer1": ImageButton(
        "buttons/normalbtn.png",
        "buttons/hoverbtn.png",
        text="Снаружи, перед дверями",
        sound="audio/click.mp3",
        size=(560, 122)
    ),

    "answer2": ImageButton(
        "buttons/normalbtn.png",
        "buttons/hoverbtn.png",
        text="Внутри, рядом со мной",
        sound="audio/click.mp3",
        size=(560, 122)
    ),

    "mirror": ImageButton(
        "buttons/normalbtn.png",
        "buttons/hoverbtn.png",
        text="Его отражение",
        sound="audio/click.mp3",
        size=(560, 122)
    ),

    "keeper": ImageButton(
        "buttons/normalbtn.png",
        "buttons/hoverbtn.png",
        text="Сам смотритель",
        sound="audio/click.mp3",
        size=(560, 122)
    )
}

icons = {
    "monster": pygame.image.load(
        "sprites/monster/hand.png"
    ).convert_alpha(),

    "balloon": pygame.image.load(
        "sprites/balloon/balloon.png"
    ).convert_alpha()
}

menu_frame = pygame.transform.scale(buttons["ramka"].image, (600, 840))
fade = pygame.image.load("sprites/effects/overlays/dark.png").convert()
eyelid = fade.copy()
end_overlay = fade.copy()
end_overlay.set_alpha(130)
credits_overlay = fade.copy()
credits_overlay.set_alpha(75)
pause_overlay = fade.copy()
pause_overlay.set_alpha(180)


broken_hand = pygame.transform.scale(icons["monster"], (500, 750))
broken_balloon = pygame.transform.scale(icons["balloon"], (500, 750))

phone_frames = {}
for state in ("ring_0", "ring_1", "active", "wave4", "wave8", "off"):
    image = pygame.image.load(f"icons/receiver/{state}.png").convert_alpha()
    phone_frames[state] = pygame.transform.scale_by(image, 6)

phone_body = pygame.Rect(54, 18, 186, 336)
normal_phone = phone_frames["ring_0"].subsurface(phone_body)
hover_phone = phone_frames["ring_1"].subsurface(phone_body)
white_phone = phone_frames["active"].subsurface(phone_body)
phone_sample = None
phone_audio = None


background_audio = {
    "menu": pygame.mixer.Sound("audio/mainmenusound.mp3"),
    "phone": pygame.mixer.Sound("audio/ringtone.mp3"),
    "breath": pygame.mixer.Sound("audio/breath.mp3"),
    "rain": pygame.mixer.Sound("audio/rain.mp3"),
    "dzin": pygame.mixer.Sound("audio/дзынь.mp3"),
    "sololift": pygame.mixer.Sound("audio/sololift.mp3"),
    "Lost": pygame.mixer.Sound("audio/Lost.mp3"),
    "Jumpscare": pygame.mixer.Sound("audio/Jumpscare.mp3"),
    "break_door": pygame.mixer.Sound("audio/выломал.mp3"),
    "touch_glass": pygame.mixer.Sound("audio/glass.mp3"),
    "explosion": pygame.mixer.Sound("audio/ball.mp3"),
    "att": pygame.mixer.Sound("audio/att.mp3"),
    "off": pygame.mixer.Sound("audio/off.mp3"),
    "udar": pygame.mixer.Sound("audio/udar.mp3")
}


anonim_voice = {
    "audio1": pygame.mixer.Sound("audio/first.mp3"),
    "audio2": pygame.mixer.Sound("audio/second.mp3"),
    "audio3": pygame.mixer.Sound("audio/three.mp3"),
    "audio4": pygame.mixer.Sound("audio/four.mp3"),
    "audio5": pygame.mixer.Sound("audio/five.mp3"),
    "audio6": pygame.mixer.Sound("audio/anonimdown.mp3"),
    "audio7": pygame.mixer.Sound("audio/зря.mp3"),
    "audio8": pygame.mixer.Sound("audio/игру.mp3"),
    "audio9": pygame.mixer.Sound("audio/long1.mp3"),
    "audio10": pygame.mixer.Sound("audio/long2.mp3"),
    "audio11": pygame.mixer.Sound("audio/long3.mp3"),
    "audio12": pygame.mixer.Sound("audio/anonimaudio13.mp3"),
    "call_man": pygame.mixer.Sound("audio/call_man.mp3"),
    "call_right": pygame.mixer.Sound("audio/call_right.mp3"),
    "call_wrong": pygame.mixer.Sound("audio/call_wrong.mp3"),
    "call_three": pygame.mixer.Sound("audio/call_three.mp3"),
    "call_mirror": pygame.mixer.Sound("audio/call_mirror.mp3"),
    "call_exit": pygame.mixer.Sound("audio/call_exit.mp3"),
    "dream": pygame.mixer.Sound("audio/dream.mp3"),
}

man_voice = {
    "audio1": pygame.mixer.Sound("audio/audioman.mp3"),
    "audio2": pygame.mixer.Sound("audio/audioman2.mp3"),
    "audio3": pygame.mixer.Sound("audio/audioman3.mp3"),
    "audio4": pygame.mixer.Sound("audio/audioman4.mp3"),
}

female_kid_voice = {
    "audio1": pygame.mixer.Sound("audio/firstkid.mp3"),
    "audio2": pygame.mixer.Sound("audio/secondkid.mp3"),
    "audio3": pygame.mixer.Sound("audio/threekid.mp3"),
    "audio4": pygame.mixer.Sound("audio/crying.mp3"),
    "audio7": pygame.mixer.Sound("audio/kid7.mp3")
}

keeper_voice = {
    "audio1": pygame.mixer.Sound("audio/keeper1.mp3"),
    "audio2": pygame.mixer.Sound("audio/keeper2.mp3"),
    "audio3": pygame.mixer.Sound("audio/keeper3.mp3"),
}

mother_voice = {
    "audio1": pygame.mixer.Sound("audio/mama1.mp3"),
    "audio2": pygame.mixer.Sound("audio/mama2.mp3"),
    "audio3": pygame.mixer.Sound("audio/mama3.mp3"),
}

monster_voice = {
    "audio7": pygame.mixer.Sound("audio/monstr.mp3")
}

female_kid_voice["audio7"].set_volume(0.08)


background_audio["menu"].set_volume(0.1)
background_audio["phone"].set_volume(0.5)
background_audio["breath"].set_volume(0.15)
background_audio["rain"].set_volume(0.15)
background_audio["sololift"].set_volume(0.15)


voice_channel = pygame.mixer.Channel(1)
man_channel = pygame.mixer.Channel(2)
kid_channel = pygame.mixer.Channel(3)
story_channel = pygame.mixer.Channel(4)

mouth_open = False
mouth_timer = 0


background_audio["menu"].play(-1)

idle_frames = [
    pygame.image.load("sprites/first_floor_person/frame_000.png").convert_alpha(),
    pygame.image.load("sprites/first_floor_person/frame_001.png").convert_alpha(),
    pygame.image.load("sprites/first_floor_person/frame_002.png").convert_alpha(),
    pygame.image.load("sprites/first_floor_person/frame_003.png").convert_alpha()
]

idle_frames = [
    pygame.transform.scale(
        frame,
        (frame.get_width() * 6, frame.get_height() * 6)
    )
    for frame in idle_frames
]

idle_frames_kid = [
    pygame.image.load("sprites/second_floor_person_idle/frame_000.png").convert_alpha(),
    pygame.image.load("sprites/second_floor_person_idle/frame_001.png").convert_alpha(),
    pygame.image.load("sprites/second_floor_person_idle/frame_002.png").convert_alpha(),
    pygame.image.load("sprites/second_floor_person_idle/frame_003.png").convert_alpha(),
    pygame.image.load("sprites/second_floor_person_idle/frame_004.png").convert_alpha(),
    pygame.image.load("sprites/second_floor_person_idle/frame_005.png").convert_alpha(),
    pygame.image.load("sprites/second_floor_person_idle/frame_006.png").convert_alpha(),
    pygame.image.load("sprites/second_floor_person_idle/frame_007.png").convert_alpha(),
    pygame.image.load("sprites/second_floor_person_idle/frame_008.png").convert_alpha(),
]

crying_frames_kid = [
    pygame.image.load("sprites/second_floor_person_crying/frame_000.png").convert_alpha(),
    pygame.image.load("sprites/second_floor_person_crying/frame_001.png").convert_alpha(),
    pygame.image.load("sprites/second_floor_person_crying/frame_002.png").convert_alpha(),
]

idle_frames_kid = [
    pygame.transform.scale(frame, (frame.get_width() * 6, frame.get_height() * 6))
    for frame in idle_frames_kid
]

crying_frames_kid = [
    pygame.transform.scale(frame, (frame.get_width() * 5, frame.get_height() * 5))
    for frame in crying_frames_kid
]


keeper_frames = []
mirror_frames = []
for number in range(5):
    image = pygame.image.load(f"sprites/keeper/frame_{number:03}.png").convert_alpha()
    keeper_frames.append(pygame.transform.scale_by(image, 6))

    image = pygame.image.load(f"sprites/keeper/mirror/frame_{number:03}.png").convert_alpha()
    reflection = pygame.transform.scale_by(image, 6)
    reflection.set_alpha(188)
    mirror_frames.append(reflection)

keeper_shadow = pygame.image.load("sprites/keeper/shadow.png").convert_alpha()
keeper_shadow = pygame.transform.scale_by(keeper_shadow, 6)
keeper_glows = interaction_fx.load_glows("sprites/keeper/hover", keeper_frames)

man_shadow = pygame.image.load("sprites/first_floor_person/shadow.png").convert_alpha()
man_shadow = pygame.transform.scale_by(man_shadow, 6)
bg["openelv"].blit(man_shadow, man_shadow.get_rect(midbottom=(930, 852)))
kid_shadow = pygame.image.load("sprites/second_floor_person_idle/shadow.png").convert_alpha()
kid_shadow = pygame.transform.scale_by(kid_shadow, 6)
for name in ("2flooropen", "2floorbroken"):
    bg[name].blit(kid_shadow, kid_shadow.get_rect(midbottom=(954, 852)))

man_character_glows = interaction_fx.load_glows(
    "sprites/effects/man_hover", idle_frames
)
kid_character_glows = interaction_fx.load_glows(
    "sprites/effects/kid_hover", idle_frames_kid
)
balloon_glows = interaction_fx.load_glows(
    "sprites/effects/balloon_hover", idle_frames_kid
)



idle_index = 0
idle_delay = 250
idle_last_update = pygame.time.get_ticks()


kid_idle_index = 0
kid_idle_delay = 250
kid_last_update = pygame.time.get_ticks()

kid_crying_index = 0
kid_crying_delay = 250
kid_crying_last_update = pygame.time.get_ticks()
att_after_phrase = False
att_playing = False


jumpscare_start = 0
glass_hitbox = pygame.Rect(270, 300, 50, 50)
first_man_hitbox = pygame.Rect(846, 474, 162, 366)
man_position = (930, 942)
keeper_position = (840, 822)
keeper_rect = keeper_frames[0].get_rect(midbottom=keeper_position)
keeper_hitbox = keeper_frames[0].get_bounding_rect().move(keeper_rect.topleft)
mirror_rect = pygame.Rect(960, 312, 204, 360)
kid_hitbox = pygame.Rect(850, 570, 190, 272)
kid_position = (970, 930)
window_clicked = False
man_clicks = 0
kid_clicks = 0
ball_confirm_open = False
man_inside = False
keeper_clicks = 0
mirror_time = 0
lantern_first = "mirror"
wake_step = 0
sealed_step = 0
sealed_floors = (3, 2, 1)
scene_start = 0


def next_scene(name):
    global scene, scene_start

    scene = name
    scene_start = pygame.time.get_ticks()


def transition():
    global running

    last_frame = screen.copy()

    for alpha in range(0, 256, 5):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        if not running:
            return

        fade.set_alpha(alpha)

        screen.blit(last_frame, (0, 0))
        screen.blit(fade, (0, 0))

        pygame.display.flip()
        pygame.time.delay(20)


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


def resume_game():
    global scene, paused_scene, pause_start, pause_background
    global call_start, jumpscare_start, idle_last_update
    global kid_last_update, kid_crying_last_update, mouth_timer, scene_start, mirror_time

    pause_time = pygame.time.get_ticks() - pause_start
    call_start += pause_time
    jumpscare_start += pause_time
    idle_last_update += pause_time
    kid_last_update += pause_time
    kid_crying_last_update += pause_time
    mouth_timer += pause_time
    scene_start += pause_time
    mirror_time += pause_time
    subtitle_fx.shift_time(pause_time)

    scene = paused_scene
    paused_scene = None
    pause_start = 0
    pause_background = None
    pygame.mixer.unpause()


def return_to_menu():
    global scene

    for sound in background_audio.values():
        sound.stop()
    voice_channel.stop()
    man_channel.stop()
    kid_channel.stop()
    story_channel.stop()
    background_audio["menu"].play(-1)
    scene = "menu"


def enter_cabin():
    global floor, second_call_step, phone_visible, scene, call_start

    voice_channel.stop()
    story_channel.stop()
    background_audio["rain"].stop()
    floor = 0
    second_call_step = 0
    phone_visible = False
    transition()
    call_start = pygame.time.get_ticks()
    background_audio["phone"].play(-1)
    buttons["phone"].image = normal_phone
    buttons["phone"].hover_image = hover_phone
    scene = "zero_floor"


def slide_doors(closed_doors, start=0, opening=False):
    part = min(max((pygame.time.get_ticks() - scene_start - start) / 800, 0), 1)
    width = int(268 * (1 - part if opening else part))

    screen.blit(closed_doors, (692, 160), (960 - width, 160, width, 700))
    screen.blit(closed_doors, (1228 - width, 160), (960, 160, width, 700))

    return part >= 1


def arrive(closed_doors, dark=0):
    if pygame.time.get_ticks() - scene_start < dark:
        screen.blit(eyelid, (0, 0))
    else:
        slide_doors(closed_doors, start=dark, opening=True)


def phone_wave():
    global phone_sample, phone_audio

    sound = voice_channel.get_sound()
    track = subtitle_fx.active_subtitles.get(id(voice_channel))

    if sound is None or track is None:
        return "wave4"

    if sound is not phone_sample:
        phone_sample = sound
        phone_audio = memoryview(sound.get_raw()).cast("h")

    rate, bits, channels = pygame.mixer.get_init()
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

    if scene in ("first_scene", "zero_floor", "question_call", "third_call", "mirror_call", "last_call"):
        pulse = (now - call_start) % 1600
        if pulse < 180 or 320 <= pulse < 500:
            x += 6 if pulse // 60 % 2 else -6
        y += max(0, 94 - (now - call_start) // 4) * 6
        phone.rect.center = phone_body.move(x, y).center
        phone.visible = True
        phone.hovered = phone.get_hitbox().collidepoint(pygame.mouse.get_pos())
        state = "ring_1" if pulse < 500 or phone.hovered else "ring_0"
    elif scene == "question_answer" and not voice_channel.get_busy():
        state = "off"
    elif scene in ("2_floor_transition", "3_floor_transition", "mirror_answer") or second_call_step == 4 and scene == "second_call":
        state = "off"
        y += min(94, max(0, (now - scene_start - 300) // 5)) * 6
    else:
        state = phone_wave()
        y += (0, 6, 12, 6)[(now - call_start) // 420 % 4]

    screen.blit(phone_frames[state], (x, y))


def first_scene():
    global scene

    if pygame.time.get_ticks() - call_start >= 60000:
        background_audio["phone"].stop()
        transition()
        subtitle_fx.play_voice(story_channel, background_audio["break_door"], "выломал", "ГОЛОС")
        scene = "first_death"
        return

    screen.blit(bg["firstscene"], (0, 0))
    background_fx.draw_rain(screen, rain_drops, RAIN_AREA)

    draw_phone()



def first_death():
    global call_step
    global scene
    global jumpscare_start
    global mouth_open, mouth_timer
    draw_first_death()

    if call_step == 0:
        subtitle_fx.play_voice(voice_channel, background_audio["Lost"], "Lost", "ГОЛОС")
        call_step = 1

    elif call_step == 1 and not voice_channel.get_busy():
        subtitle_fx.play_voice(voice_channel, anonim_voice["audio12"], "anonimaudio13", "НЕИЗВЕСТНАЯ")
        mouth_open = False
        mouth_timer = pygame.time.get_ticks()
        call_step = 2

    elif call_step == 2 and voice_channel.get_busy():
        if pygame.time.get_ticks() - mouth_timer >= 120:
            mouth_open = not mouth_open
            mouth_timer = pygame.time.get_ticks()

    elif call_step == 2:
        scene = "jumpscare"
        jumpscare_start = pygame.time.get_ticks()
        subtitle_fx.play_voice(story_channel, background_audio["Jumpscare"], "Jumpscare", "ГОЛОС")


def draw_first_death():
    if call_step < 2:
        screen.blit(bg["scoop"], (0, 0))
    elif mouth_open:
        screen.blit(bg["open_mouth_anonim"], (0, 0))
    else:
        screen.blit(bg["close_mouth_anonim"], (0, 0))

    background_fx.draw_rain(
        screen, rain_drops, RAIN_AREA,
        death=bg["firstscene"], closeup=call_step >= 2
    )


def draw_jumpscare():
        global scene
        screen.blit(bg["jumpscare"], (0, 0))
        if pygame.time.get_ticks() - jumpscare_start  >= 5000:
            scene = "first_return"

def draw_first_return():
    screen.blit(bg["first_return"], (0, 0))
    screen.blit(fonts["first"], fonts["first"].get_rect(center=(960, 430)))
    screen.blit(fonts["second"], fonts["second"].get_rect(center=(960, 530)))
    buttons["safe_return"].blit(screen, (810, 640))




def call():
    global call_step
    global scene

    screen.blit(bg["firstscene"], (0, 0))
    background_fx.draw_rain(screen, rain_drops, RAIN_AREA)
    draw_phone()

    if call_step == 0:
        subtitle_fx.play_voice(voice_channel, anonim_voice["audio1"], "first", "НЕИЗВЕСТНАЯ")
        call_step = 1

    elif call_step == 1:
        if not voice_channel.get_busy():
            subtitle_fx.play_voice(voice_channel, anonim_voice["audio2"], "second", "НЕИЗВЕСТНАЯ")
            call_step = 2

    elif call_step == 2:
        if not voice_channel.get_busy():
            subtitle_fx.play_voice(voice_channel, anonim_voice["audio3"], "three", "НЕИЗВЕСТНАЯ")
            call_step = 3

    elif call_step == 3:
        if not voice_channel.get_busy():
            subtitle_fx.play_voice(voice_channel, anonim_voice["audio4"], "four", "НЕИЗВЕСТНАЯ")
            call_step = 4

    elif call_step == 4:
        if not voice_channel.get_busy():
            subtitle_fx.play_voice(voice_channel, anonim_voice["audio5"], "five", "НЕИЗВЕСТНАЯ")
            call_step = 5

    elif call_step == 5:
        if not voice_channel.get_busy():
            subtitle_fx.play_voice(voice_channel, anonim_voice["audio6"], "anonimdown", "НЕИЗВЕСТНАЯ")
            call_step = 6

    elif call_step == 6:
        if not voice_channel.get_busy():
            background_audio["breath"].stop()
            transition()
            background_audio["rain"].play(-1)
            scene = "after_call"

def after_call():
    screen.blit(bg["firstscene"], (0, 0))
    background_fx.draw_rain(screen, rain_drops, RAIN_AREA)
    buttons["sleep"].blit(screen, (1500, 800))
    buttons["leave"].blit(screen, (1500, 900))

def spawn_elevator():
    global second_call_step
    global scene
    global phone_visible
    screen.blit(bg["elevator"], (0, 0))
    background_fx.draw_rain(screen, rain_drops, RAIN_AREA, elevator=True)

    if second_call_step == 0:
        subtitle_fx.play_voice(voice_channel, anonim_voice["audio7"], "зря", "НЕИЗВЕСТНАЯ")
        second_call_step = 1

    elif second_call_step == 1:
        if not voice_channel.get_busy():
            subtitle_fx.play_voice(voice_channel, anonim_voice["audio8"], "игру", "НЕИЗВЕСТНАЯ")
            second_call_step = 2
    if second_call_step == 2 and not voice_channel.get_busy():
        phone_visible = True

    if phone_visible:
        buttons["enter_elevator"].blit(screen, (1500, 900))







def hallway():
    screen.blit(bg["coridor"], (0, 0))
    buttons["leave"].blit(screen, (1500, 900))


def entrance():
    screen.blit(bg["entrance"], (0, 0))
    buttons["enter_elevator"].blit(screen, (1500, 900))


def zero_floor():
    screen.blit(bg["zero_floor"], (0, 0))
    draw_phone()

def second_call():
    global second_call_step
    global phone_visible, scene_start

    screen.blit(bg["zero_floor"], (0, 0))

    if phone_visible:
        buttons["phone"].image = white_phone
        buttons["phone"].hover_image = white_phone
        draw_phone()

    if second_call_step == 0:
        subtitle_fx.play_voice(voice_channel, anonim_voice["audio9"], "long1", "НЕИЗВЕСТНАЯ")
        second_call_step = 1

    elif second_call_step == 1:
        if not voice_channel.get_busy():
            subtitle_fx.play_voice(voice_channel, anonim_voice["audio10"], "long2", "НЕИЗВЕСТНАЯ")
            second_call_step = 2

    elif second_call_step == 2:
        if not voice_channel.get_busy():
            subtitle_fx.play_voice(voice_channel, anonim_voice["audio11"], "long3", "НЕИЗВЕСТНАЯ")
            second_call_step = 3

    elif second_call_step == 3:
        if not voice_channel.get_busy():
            phone_visible = False
            scene_start = pygame.time.get_ticks()
            second_call_step = 4
            background_audio["sololift"].play(-1)

    elif second_call_step == 4:
        elevator_panel.blit(screen, 1)
        draw_phone()


def first_floor():
    global idle_index, idle_last_update

    screen.blit(bg["openelv"], (0, 0))

    now = pygame.time.get_ticks()

    if now - idle_last_update >= idle_delay:
        idle_index = (idle_index + 1) % len(idle_frames)
        idle_last_update = now

    character_image = idle_frames[idle_index]
    character_rect = character_image.get_rect(
        midbottom=man_position
    )

    screen.blit(character_image, character_rect)

    if man_clicks < 3 and not man_channel.get_busy():
        interaction_fx.draw_character_hint(
            screen,
            first_man_hitbox,
            character_image,
            character_rect,
            man_character_glows[idle_index],
            "ПОСМОТРЕТЬ НА НЕГО" if man_clicks == 1 else "НАЖМИ, ЧТОБЫ ПОГОВОРИТЬ",
            hover_hint_font
        )

    if man_clicks >= 3 and not man_channel.get_busy():
        buttons["choose1"].blit(screen, (1500, 800))
        buttons["choose2"].blit(screen, (1500, 900))

    arrive(bg["zero_floor"])

def man_closeup():
    global scene
    global mouth_open
    global mouth_timer
    now = pygame.time.get_ticks()

    if man_channel.get_busy():
        if now - mouth_timer >= 120:
            mouth_open = not mouth_open
            mouth_timer = now
    else:
        background_audio["dzin"].play()
        transition()
        mouth_open = False
        start_question_call()
        return

    if mouth_open:
        screen.blit(bg["open_mouth"], (0, 0))
    else:
        screen.blit(bg["close_mouth"], (0, 0))

def start_phone_call(name):
    global call_start

    call_start = pygame.time.get_ticks()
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


def phone_scene(background):
    screen.blit(bg[background], (0, 0))
    draw_phone()


def start_question_call():
    start_phone_call("question_call")


def first_floor_close():
    screen.blit(bg["openelv"], (0, 0))

    character_image = idle_frames[idle_index]
    screen.blit(character_image, character_image.get_rect(midbottom=man_position))

    if slide_doors(bg["zero_floor"]):
        start_question_call()


def draw_question(first, second):
    screen.blit(bg["zero_floor"], (0, 0))

    draw_phone()
    if not voice_channel.get_busy():
        buttons[first].blit(screen, (1260, 720))
        buttons[second].blit(screen, (1260, 860))


def question_answer():
    phone_scene("zero_floor")

    if pygame.time.get_ticks() - scene_start >= 1800 and not voice_channel.get_busy():
        next_scene("2_floor_transition")


def second_floor_transition():
    screen.blit(bg["zero_floor"], (0, 0))
    elevator_panel.blit(screen, 2)
    draw_phone()

def second_floor():
    global scene, kid_idle_index, kid_last_update

    screen.blit(bg["2flooropen"], (0, 0))

    now = pygame.time.get_ticks()

    if now - kid_last_update >= kid_idle_delay:
        kid_idle_index = (kid_idle_index + 1) % len(idle_frames_kid)
        kid_last_update = now

    character_image = idle_frames_kid[kid_idle_index]
    character_rect = character_image.get_rect(
        midbottom=(970, 930)
    )

    screen.blit(character_image, character_rect)

    if kid_clicks < 3 and not kid_channel.get_busy():
        interaction_fx.draw_character_hint(
            screen,
            kid_hitbox,
            character_image,
            character_rect,
            kid_character_glows[kid_idle_index],
            "НАЖМИ, ЧТОБЫ ПОГОВОРИТЬ",
            hover_hint_font
        )

    elif kid_clicks >= 3 and not kid_channel.get_busy():
        if ball_confirm_open:
            interaction_fx.draw_balloon_confirmation(
                screen, fade, buttons, hover_hint_font, confirm_title_font
            )
        else:
            interaction_fx.draw_balloon_hint(
                screen,
                character_rect,
                balloon_glows[kid_idle_index],
                "ЛОПНУТЬ ШАРИК",
                hover_hint_font
            )
            buttons["close_doors"].blit(screen, (1500, 900))

    arrive(bg["2floorclose"], 350)


def crying_kid():
    global kid_crying_index, kid_crying_last_update
    global att_after_phrase, att_playing, scene, scene_start

    now = pygame.time.get_ticks()

    if att_after_phrase and not kid_channel.get_busy():
        subtitle_fx.play_voice(story_channel, background_audio["att"], "att", "ГОЛОС")
        att_after_phrase = False
        att_playing = True

    elif att_playing and not story_channel.get_busy():
        subtitle_fx.play_voice(story_channel, background_audio["udar"], "udar", "ГОЛОС")
        att_playing = False
        scene = "brokenlift2"
        scene_start = now
        subtitle_fx.play_voice(
            kid_channel, female_kid_voice["audio7"], "kid7", "ДЕВОЧКА",
            loops=-1, show_subtitles=False
        )
        subtitle_fx.play_voice(man_channel, monster_voice["audio7"], "monstr", "ЧУДОВИЩЕ")
        broken_lift()
        return

    screen.blit(bg["2flooropen"], (0, 0))

    if now - scene_start < 700:
        screen.blit(eyelid, (0, 0))
        return

    if now - kid_crying_last_update >= kid_crying_delay:
        kid_crying_index = (kid_crying_index + 1) % len(crying_frames_kid)
        kid_crying_last_update = now

    character_image = crying_frames_kid[kid_crying_index]
    character_rect = character_image.get_rect(
        midbottom=(960, 910)
    )

    screen.blit(character_image, character_rect)

def broken_lift():
    global kid_crying_index, kid_crying_last_update

    screen.blit(bg["2floorbroken"], (0, 0))

    now = pygame.time.get_ticks()

    if now - kid_crying_last_update >= kid_crying_delay:
        kid_crying_index = (kid_crying_index + 1) % len(crying_frames_kid)
        kid_crying_last_update = now

    character_image = crying_frames_kid[kid_crying_index]
    character_rect = character_image.get_rect(
        midbottom=(960, 910)
    )

    screen.blit(character_image, character_rect)

    part = min((now - scene_start) / 900, 1)
    hand_rect = broken_hand.get_rect(midtop=(860, -30 - int(780 * (1 - part))))
    screen.blit(broken_balloon, hand_rect)
    screen.blit(broken_hand, hand_rect)

    if not man_channel.get_busy():
        buttons["give_ball"].blit(screen, (1450, 900))


def give_ball():
    elapsed = pygame.time.get_ticks() - scene_start

    if elapsed < 200 or 300 <= elapsed < 450:
        screen.blit(bg["2floorbroken"], (0, 0))
        character_image = crying_frames_kid[kid_crying_index]
        screen.blit(character_image, character_image.get_rect(midbottom=(960, 910)))
        screen.blit(broken_balloon, (610, -30))
        screen.blit(broken_hand, (610, -30))
    else:
        screen.blit(eyelid, (0, 0))

    if elapsed >= 1150:
        next_scene("brokenlift3")


def broken_lift_after_give():
    global kid_idle_index, kid_last_update

    screen.blit(bg["2floorbroken"], (0, 0))

    now = pygame.time.get_ticks()

    if now - kid_last_update >= kid_idle_delay:
        kid_idle_index = (kid_idle_index + 1) % len(idle_frames_kid)
        kid_last_update = now

    character_image = idle_frames_kid[kid_idle_index]
    character_rect = character_image.get_rect(
        midbottom=(970, 930)
    )

    screen.blit(character_image, character_rect)

    part = min(max((now - scene_start - 500) / 1100, 0), 1)
    screen.blit(broken_hand, (610, -30 - int(780 * part)))

    if now - scene_start >= 3000:
        transition()
        start_phone_call("third_call")


def second_floor_close():
    screen.blit(bg["2flooropen"], (0, 0))

    character_image = idle_frames_kid[kid_idle_index]
    screen.blit(character_image, character_image.get_rect(midbottom=kid_position))

    if slide_doors(bg["2floorclose"]):
        next_scene("safe_floor_exit")


def safe_floor_exit():
    elapsed = pygame.time.get_ticks() - scene_start

    screen.blit(bg["2floorclose"], (0, 0))
    interaction_fx.draw_safe_floor_exit(screen, hover_hint_font, elapsed >= 700)

    if elapsed >= 3500:
        start_phone_call("third_call")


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
    global mirror_time

    now = pygame.time.get_ticks()

    if keeper_clicks < 3 or man_channel.get_busy():
        mirror_time = now

    elapsed = now - mirror_time
    early = min(max((elapsed - 100) // 250, 0), 3)
    late = min(max((elapsed - 1600) // 250, 0), 3)

    if lantern_first == "mirror":
        mirror_number = early
        keeper_number = late
    else:
        mirror_number = late
        keeper_number = early

    if keeper_clicks < 3 or man_channel.get_busy():
        if (now - scene_start) % 3000 >= 1700:
            keeper_number = 4
            mirror_number = 4
    character_rect = draw_keeper(keeper_number, mirror_number)

    if keeper_clicks < 3 and not man_channel.get_busy():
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

    if pygame.time.get_ticks() - scene_start >= 2000:
        start_phone_call("last_call")


def last_voice():
    global wake_step

    phone_scene("zero_floor")

    if not voice_channel.get_busy():
        background_audio["sololift"].stop()
        background_audio["dzin"].play()
        transition()
        wake_step = 0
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
    global wake_step

    elapsed = pygame.time.get_ticks() - scene_start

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

    if wake_step == 0 and elapsed >= 1000:
        subtitle_fx.play_voice(voice_channel, mother_voice["audio1"], "mama1", "МАМА")
        wake_step = 1

    elif wake_step == 1 and elapsed >= 7000 and not voice_channel.get_busy():
        subtitle_fx.play_voice(voice_channel, mother_voice["audio2"], "mama2", "МАМА")
        wake_step = 2

    elif wake_step == 2 and not voice_channel.get_busy():
        subtitle_fx.play_voice(voice_channel, mother_voice["audio3"], "mama3", "МАМА")
        wake_step = 3

    elif wake_step == 3 and elapsed >= 12000 and not voice_channel.get_busy():
        transition()
        background_audio["menu"].play(-1)
        next_scene("good_end")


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
    global mouth_open, mouth_timer

    elapsed = pygame.time.get_ticks() - scene_start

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
        mouth_open = False
        mouth_timer = pygame.time.get_ticks()
        next_scene("bad_whisper")
        subtitle_fx.play_voice(voice_channel, anonim_voice["dream"], "dream", "НЕИЗВЕСТНАЯ")
        screen.blit(bg["close_mouth_anonim_near"], (0, 0))


def bad_whisper():
    global mouth_open, mouth_timer, sealed_step

    now = pygame.time.get_ticks()
    elapsed = (now - scene_start) / 1000

    if now - mouth_timer >= 120:
        mouth_open = not mouth_open
        mouth_timer = now

    speaking = elapsed < 0.9 or 2.05 <= elapsed < 3 or 3.55 <= elapsed < 5.2

    if mouth_open and speaking:
        screen.blit(bg["open_mouth_anonim_near"], (0, 0))
    else:
        screen.blit(bg["close_mouth_anonim_near"], (0, 0))

    if not voice_channel.get_busy():
        background_audio["breath"].stop()
        transition()
        background_audio["sololift"].play(-1)
        sealed_step = 0
        next_scene("sealed_lift")


def sealed_lift():
    screen.blit(bg["zero_floor"], (0, 0))

    if pygame.time.get_ticks() - scene_start >= 1200 and not voice_channel.get_busy():
        elevator_panel.blit(screen, sealed_floors[sealed_step])


def sealed_open():
    global sealed_step

    elapsed = pygame.time.get_ticks() - scene_start

    if sealed_step < 2:
        screen.blit(sealed_cabins[sealed_step], (0, 0))

        if elapsed < 2800:
            slide_doors(bg["zero_floor"], opening=True)
        elif slide_doors(bg["zero_floor"], start=2800):
            sealed_step += 1
            next_scene("sealed_lift")

            if sealed_step == 1:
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
    elapsed = pygame.time.get_ticks() - scene_start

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


def good_end():
    elapsed = pygame.time.get_ticks() - scene_start

    screen.blit(bg["courtyard"], (0, 0))
    screen.blit(credits_overlay, (0, 0))
    menu_fx.draw_credits(screen, elapsed, menu_title_font, menu_text_font)

    if elapsed >= 4000:
        buttons["safe_return"].blit(screen, (1560, 960))


paused_scene = None
pause_background = None
pause_start = 0
running = True

while running:
    if scene != "pause":
        background_fx.update_rain(rain_drops, RAIN_AREA, dt)

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            if scene == "pause":
                resume_game()
            elif scene == "info":
                background_audio["sololift"].stop()
                background_audio["menu"].play(-1)
                scene = "menu"
            elif scene != "menu":
                paused_scene = scene
                pause_background = screen.copy()
                pause_start = pygame.time.get_ticks()
                pygame.mixer.pause()
                scene = "pause"
            continue

        if scene == "pause":
            if buttons["pause_continue"].click(event):
                resume_game()
            elif buttons["pause_menu"].click(event):
                pygame.mixer.unpause()
                for sound in background_audio.values():
                    sound.stop()
                voice_channel.stop()
                man_channel.stop()
                kid_channel.stop()
                story_channel.stop()
                background_audio["menu"].play(-1)
                scene = "menu"
                paused_scene = None
                pause_background = None
                pause_start = 0
            continue

        if scene == "info":
            if buttons["return"].click(event):
                background_audio["sololift"].stop()
                background_audio["menu"].play(-1)
                scene = "menu"
            continue

        if scene == "menu":

            if buttons["start"].click(event):
                call_step = 0
                second_call_step = 0
                floor = 0
                mistakes = 0
                man_clicks = 0
                kid_clicks = 0
                ball_confirm_open = False
                phone_visible = False
                window_clicked = False
                man_inside = False
                keeper_clicks = 0
                lantern_first = random.choice(("mirror", "keeper"))
                att_after_phrase = False
                att_playing = False
                mouth_open = False
                idle_index = 0
                kid_idle_index = 0
                kid_crying_index = 0
                buttons["phone"].image = normal_phone
                buttons["phone"].hover_image = hover_phone
                transition()

                background_audio["menu"].stop()
                background_audio["phone"].play(-1)
                call_start = pygame.time.get_ticks()
                scene = "first_scene"

            elif buttons["exit"].click(event):
                running = False

            elif buttons["info"].click(event):
                background_audio["menu"].stop()
                background_audio["sololift"].play(-1)
                scene = "info"

        elif scene == "first_scene":

            if pygame.time.get_ticks() - call_start < 60000 and buttons["phone"].click(event):
                background_audio["phone"].stop()

                buttons["phone"].image = white_phone
                buttons["phone"].hover_image = white_phone

                background_audio["breath"].play(-1)

                call_step = 0
                scene = "call"
        elif scene == "after_call":
            if buttons["leave"].click(event):
                background_audio["rain"].stop()
                transition()
                scene = "hallway"  
            elif buttons["sleep"].click(event):
                subtitle_fx.play_voice(story_channel, background_audio["off"], "off", "ГОЛОС")
                phone_visible = False
                second_call_step = 0
                scene = "elevator"
        elif scene == "hallway":
            if buttons["leave"].click(event):
                transition()
                scene = "entrance"
        elif scene == "entrance":
            if buttons["enter_elevator"].click(event):
                enter_cabin()
        elif scene == "elevator":
            if phone_visible and buttons["enter_elevator"].click(event):
                enter_cabin()
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if glass_hitbox.collidepoint(event.pos) and not window_clicked:
                    background_audio["touch_glass"].play()
                    window_clicked = True


        elif floor == 0 and scene == "zero_floor":
            if buttons["phone"].click(event):
                background_audio["phone"].stop()
                second_call_step = 0
                phone_visible = True
                scene = "second_call"
        elif scene == "second_call":
           if second_call_step == 4:
               if elevator_panel.click(event, 1):
                   floor = 1
                   next_scene("1_floor")
        elif scene == "1_floor":
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and not man_channel.get_busy():
                if man_clicks < 3 and first_man_hitbox.collidepoint(event.pos):
                    man_clicks += 1

                    if man_clicks == 1:
                        subtitle_fx.play_voice(man_channel, man_voice["audio1"], "audioman", "МУЖЧИНА")
                    elif man_clicks == 2:
                        subtitle_fx.play_voice(man_channel, man_voice["audio2"], "audioman2", "МУЖЧИНА")
                    elif man_clicks == 3:
                        subtitle_fx.play_voice(man_channel, man_voice["audio3"], "audioman3", "МУЖЧИНА")

            if man_clicks >= 3 and not man_channel.get_busy():
                if buttons["choose1"].click(event):
                    mistakes += 1
                    man_inside = True
                    subtitle_fx.play_voice(man_channel, man_voice["audio4"], "audioman4", "МУЖЧИНА")
                    mouth_open = False
                    mouth_timer = pygame.time.get_ticks()
                    scene = "man_closeup"

                elif buttons["choose2"].click(event):
                    next_scene("1_floor_close")

        elif scene == "question_call":
            if buttons["phone"].click(event):
                answer_phone("question", "call_man", "call_man")

        elif scene == "question":
            if buttons["answer1"].click(event):
                answer_phone("question_answer", "call_right", "call_right")

            elif buttons["answer2"].click(event):
                mistakes += 1
                answer_phone("question_answer", "call_wrong", "call_wrong")

        elif scene == "third_call":
            if buttons["phone"].click(event):
                answer_phone("third_voice", "call_three", "call_three")

        elif scene == "3_floor_transition":
            if elevator_panel.click(event, 3):
                background_audio["sololift"].stop()
                floor = 3
                background_audio["sololift"].play(-1)
                next_scene("3_floor")

        elif scene == "3_floor":
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and not man_channel.get_busy():
                if keeper_clicks < 3 and keeper_hitbox.collidepoint(event.pos):
                    keeper_clicks += 1

                    if keeper_clicks == 1:
                        subtitle_fx.play_voice(man_channel, keeper_voice["audio1"], "keeper1", "СМОТРИТЕЛЬ")
                    elif keeper_clicks == 2:
                        subtitle_fx.play_voice(man_channel, keeper_voice["audio2"], "keeper2", "СМОТРИТЕЛЬ")
                    elif keeper_clicks == 3:
                        subtitle_fx.play_voice(man_channel, keeper_voice["audio3"], "keeper3", "СМОТРИТЕЛЬ")

        elif scene == "mirror_call":
            if buttons["phone"].click(event):
                answer_phone("mirror_question", "call_mirror", "call_mirror")

        elif scene == "mirror_question":
            answer = ""
            if buttons["mirror"].click(event):
                answer = "mirror"
            elif buttons["keeper"].click(event):
                answer = "keeper"

            if answer and answer != lantern_first:
                mistakes += 1

                if mistakes >= 3:
                    start_bad_end()
                else:
                    next_scene("mirror_answer")

            elif answer:
                next_scene("mirror_answer")

        elif scene == "sealed_lift":
            if elevator_panel.click(event, sealed_floors[sealed_step]):
                next_scene("sealed_open")

        elif scene == "last_call":
            if buttons["phone"].click(event):
                answer_phone("last_voice", "call_exit", "call_exit")

        elif scene in ("good_end", "bad_end"):
            if buttons["safe_return"].click(event):
                return_to_menu()

        elif scene == "first_return":
            if event.type == pygame.KEYDOWN and (
                event.key == pygame.K_r or event.scancode == pygame.KSCAN_R
            ):
                return_to_menu()

            elif buttons["safe_return"].click(event):
                return_to_menu()

        elif scene == "2_floor_transition":
            if elevator_panel.click(event, 2):
                background_audio["sololift"].stop()
                floor = 2
                background_audio["sololift"].play(-1)
                next_scene("2_floor")

        elif scene == "2_floor":
            if ball_confirm_open:
                if buttons["confirm_pop"].click(event):
                    ball_confirm_open = False
                    mistakes += 1
                    att_after_phrase = True
                    att_playing = False
                    story_channel.stop()
                    background_audio["explosion"].play()

                    if mistakes >= 3:
                        start_bad_end()
                        continue

                    subtitle_fx.play_voice(kid_channel, female_kid_voice["audio4"], "crying", "ДЕВОЧКА")
                    kid_crying_index = 0
                    kid_crying_last_update = pygame.time.get_ticks()
                    next_scene("crying_kid")

                elif buttons["cancel_pop"].click(event):
                    ball_confirm_open = False

            elif kid_clicks >= 3 and not kid_channel.get_busy():
                if buttons["close_doors"].click(event):
                    next_scene("2_floor_close")

                elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and interaction_fx.is_over_image(
                    balloon_glows[kid_idle_index],
                    balloon_glows[kid_idle_index].get_rect(midbottom=kid_position),
                    event.pos
                ):
                    ball_confirm_open = True

            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and not kid_channel.get_busy():
                if kid_clicks < 3 and kid_hitbox.collidepoint(event.pos):
                    kid_clicks += 1

                    if kid_clicks == 1:
                        subtitle_fx.play_voice(kid_channel, female_kid_voice["audio1"], "firstkid", "ДЕВОЧКА")
                    elif kid_clicks == 2:
                        subtitle_fx.play_voice(kid_channel, female_kid_voice["audio2"], "secondkid", "ДЕВОЧКА")
                    elif kid_clicks == 3:
                        subtitle_fx.play_voice(kid_channel, female_kid_voice["audio3"], "threekid", "ДЕВОЧКА")


        elif scene == "brokenlift2":
            if not man_channel.get_busy() and buttons["give_ball"].click(event):
                kid_channel.stop()
                man_channel.stop()
                background_audio["off"].play()
                kid_idle_index = 0
                kid_last_update = pygame.time.get_ticks()
                next_scene("give_ball")

    for button in buttons.values():
        button.visible = False
    elevator_panel.visible = False

    if scene == "menu":
        menu()

    elif scene == "first_scene":
        first_scene()

    elif scene == "call":
        call()

    elif scene == "after_call":
        after_call()

    elif scene == "hallway":
        hallway()

    elif scene == "entrance":
        entrance()

    elif scene == "jumpscare":
        draw_jumpscare()

    elif scene == "elevator":
        spawn_elevator()

    elif floor == 0 and scene == "zero_floor":
        zero_floor()

    elif floor == 1 and scene == "1_floor":
        first_floor()

    elif scene == "second_call":
        second_call()

    elif scene == "first_death":

        first_death()

    elif scene == "first_return":
        draw_first_return()

    elif scene == "man_closeup":
        man_closeup()

    elif scene == "1_floor_close":
        first_floor_close()

    elif scene == "question_call":
        phone_scene("zero_floor")

    elif scene == "question":
        draw_question("answer1", "answer2")

    elif scene == "question_answer":
        question_answer()

    elif scene == "2_floor_transition":
        second_floor_transition()

    elif floor == 2 and scene == "2_floor":
        second_floor()

    elif scene == "crying_kid":
        crying_kid()

    elif scene == "2_floor_close":
        second_floor_close()

    elif scene == "safe_floor_exit":
        safe_floor_exit()

    elif scene == "brokenlift2":
        broken_lift()

    elif scene == "give_ball":
        give_ball()

    elif scene == "brokenlift3":
        broken_lift_after_give()

    elif scene == "third_call":
        phone_scene("2floorclose")

    elif scene == "third_voice":
        third_voice()

    elif scene == "3_floor_transition":
        third_floor_transition()

    elif floor == 3 and scene == "3_floor":
        third_floor()

    elif scene == "3_floor_close":
        third_floor_close()

    elif scene == "mirror_call":
        phone_scene("zero_floor")

    elif scene == "mirror_question":
        draw_question("mirror", "keeper")

    elif scene == "mirror_answer":
        mirror_answer()

    elif scene == "last_call":
        phone_scene("zero_floor")

    elif scene == "last_voice":
        last_voice()

    elif scene == "bad_entry":
        bad_entry()

    elif scene == "bad_whisper":
        bad_whisper()

    elif scene == "bad_end":
        bad_end()

    elif scene == "sealed_lift":
        sealed_lift()

    elif scene == "sealed_open":
        sealed_open()

    elif scene == "wake_up":
        wake_up()

    elif scene == "good_end":
        good_end()

    elif scene == "info":
        info()

    elif scene == "pause":
        menu_fx.draw_pause(
            screen,
            pause_background,
            pause_overlay,
            menu_frame,
            buttons,
            menu_title_font,
            menu_text_font
        )

    if scene != "pause":
        subtitle_fx.draw_subtitles(screen, subtitle_font, subtitle_name_font)
    pygame.display.flip()
    dt = min(clock.tick(FPS) / 1000, 0.05)


pygame.quit()
