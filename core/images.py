import pygame
import background_fx
from imagebutton import ElevatorPanel
from core.window import WIDTH, HEIGHT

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

icons = {
    "monster": pygame.image.load(
        "sprites/monster/hand.png"
    ).convert_alpha(),

    "balloon": pygame.image.load(
        "sprites/balloon/balloon.png"
    ).convert_alpha()
}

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
