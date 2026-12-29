import pygame
import game
from core.window import screen
from core.images import fade, eyelid
from core.sounds import background_audio, voice_channel, man_channel, kid_channel, story_channel


def next_scene(name):
    game.scene = name
    game.scene_start = pygame.time.get_ticks()


def transition():
    if not game.running:
        return

    last_frame = screen.copy()

    for alpha in range(0, 256, 5):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game.running = False
                return

        fade.set_alpha(alpha)

        screen.blit(last_frame, (0, 0))
        screen.blit(fade, (0, 0))

        pygame.display.flip()
        pygame.time.delay(20)


def slide_doors(closed_doors, start=0, opening=False):
    part = min(max((pygame.time.get_ticks() - game.scene_start - start) / 800, 0), 1)
    width = int(268 * (1 - part if opening else part))

    screen.blit(closed_doors, (692, 160), (960 - width, 160, width, 700))
    screen.blit(closed_doors, (1228 - width, 160), (960, 160, width, 700))

    return part >= 1


def arrive(closed_doors, dark=0):
    if pygame.time.get_ticks() - game.scene_start < dark:
        screen.blit(eyelid, (0, 0))
    else:
        slide_doors(closed_doors, start=dark, opening=True)


def return_to_menu():
    for sound in background_audio.values():
        sound.stop()
    voice_channel.stop()
    man_channel.stop()
    kid_channel.stop()
    story_channel.stop()
    background_audio["menu"].play(-1)
    game.scene = "menu"
