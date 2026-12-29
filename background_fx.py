import random

import pygame


ROOM_GLASS = (
    [(3, 26), (58, 44), (58, 198), (3, 191)],
    [(85, 58), (135, 71), (135, 211), (85, 204)],
    [(3, 217), (58, 225), (58, 406), (3, 408)],
    [(85, 227), (135, 234), (135, 403), (85, 405)]
)
LIFT_GLASS = (
    [(4, 16), (68, 33), (68, 187), (4, 178)],
    [(91, 41), (139, 55), (139, 200), (91, 193)],
    [(4, 207), (68, 216), (68, 233), (54, 244), (44, 294),
     (33, 315), (12, 343), (4, 382)],
    [(91, 217), (139, 224), (139, 395), (129, 395), (129, 342),
     (120, 325), (130, 287), (128, 251), (110, 231), (91, 229)]
)

CLOSEUP_GLASS = (
    (0, 0, 15, 224),
    (15, 0, 39, 235),
    (54, 0, 32, 245),
    (86, 0, 30, 254),
    (116, 0, 26, 265)
)


def load_room(path, size):
    image = pygame.image.load(path).convert()
    return pygame.transform.scale(image, size)


def glass_mask(size, panes):
    mask = pygame.Surface(size, pygame.SRCALPHA)
    for pane in panes:
        pygame.draw.polygon(mask, (255, 255, 255, 255), pane)
    return mask


def create_rain(area, count=8):
    drops = []

    for _ in range(count * len(ROOM_GLASS)):
        speed = random.uniform(230, 540)
        drops.append([
            random.uniform(0, area.width),
            random.uniform(0, area.height),
            speed,
            int(speed / 26),
            int(speed / 180)
        ])

    return {
        "drops": drops,
        "layer": pygame.Surface(area.size, pygame.SRCALPHA),
        "room": glass_mask(area.size, ROOM_GLASS),
        "elevator": glass_mask(area.size, LIFT_GLASS)
    }


def update_rain(rain, area, dt):
    for drop in rain["drops"]:
        distance = drop[2] * dt
        drop[0] = (drop[0] - distance * 0.07) % area.width
        drop[1] += distance

        if drop[1] > area.height:
            drop[0] = random.uniform(0, area.width)
            drop[1] = -drop[3]


def draw_rain(screen, rain, area, elevator=False, death=None, closeup=False):
    layer = rain["layer"]
    layer.fill((0, 0, 0, 0))

    for x, y, speed, length, width in rain["drops"]:
        x, y = int(x), int(y)
        alpha = int(speed * 0.32)
        pygame.draw.line(
            layer, (100, 146, 176, alpha // 2),
            (x + 1, y), (x, y + length), width
        )
        pygame.draw.line(
            layer, (142, 183, 209, alpha),
            (x, y + length * 2 // 3), (x, y + length), width
        )

    mask = rain["elevator"] if elevator else rain["room"]
    layer.blit(mask, (0, 0), special_flags=pygame.BLEND_RGBA_MULT)

    if death is None:
        screen.blit(layer, area.topleft)
        return

    panes = CLOSEUP_GLASS if closeup else (layer.get_rect(),)
    for visible in panes:
        window = pygame.Rect(visible).move(area.topleft)
        screen.blit(death, window, window)
        screen.blit(layer, window, visible)
