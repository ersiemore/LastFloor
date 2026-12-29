import pygame
import interaction_fx
from core.images import bg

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

idle_delay = 250

kid_idle_delay = 250

kid_crying_delay = 250

first_man_hitbox = pygame.Rect(846, 474, 162, 366)
man_position = (930, 942)
keeper_position = (840, 822)
keeper_rect = keeper_frames[0].get_rect(midbottom=keeper_position)
keeper_hitbox = keeper_frames[0].get_bounding_rect().move(keeper_rect.topleft)
mirror_rect = pygame.Rect(960, 312, 204, 360)
kid_hitbox = pygame.Rect(850, 570, 190, 272)
kid_position = (970, 930)
