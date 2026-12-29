import os
import pygame


loaded_images = {}
loaded_sounds = {}
fitted_buttons = {}


def load_image(path):
    if path not in loaded_images:
        loaded_images[path] = pygame.image.load(path).convert_alpha()
    return loaded_images[path]


def load_sound(path):
    if path not in loaded_sounds:
        loaded_sounds[path] = pygame.mixer.Sound(path)
    return loaded_sounds[path]


def fit_button(image, size):
    key = (image, tuple(size))
    if key not in fitted_buttons:
        plate = image.subsurface(image.get_bounding_rect(min_alpha=40))
        fitted = plate.get_rect().fit(pygame.Rect((0, 0), size))
        fitted_buttons[key] = pygame.transform.scale(plate, fitted.size)
    return fitted_buttons[key]


class ImageButton:
    def __init__(
            self,
            image,
            hover_image=None,
            text="",
            sound=None,
            size=None,
            font_size=32,
            text_color=(255, 255, 255),
            position=(0, 0)
    ):

        self.image = load_image(image)


        if hover_image:
            self.hover_image = load_image(hover_image)
        else:
            self.hover_image = self.image


        if size and text:
            self.image = fit_button(self.image, size)
            self.hover_image = fit_button(self.hover_image, size)
        elif size:
            self.image = pygame.transform.scale(self.image, size)
            self.hover_image = pygame.transform.scale(
                self.hover_image,
                size
            )


        self.rect = pygame.Rect(position, size or self.image.get_size())


        self.text = text
        font_path = os.path.join(os.path.dirname(__file__), "fonts", "PixCyrillic.ttf")
        self.font = pygame.font.Font(font_path, font_size)
        self.text_color = text_color


        if sound:
            self.sound = load_sound(sound)
        else:
            self.sound = None

        self.hovered = False
        self.visible = False

    def get_hitbox(self):
        image_rect = self.image.get_rect(center=self.rect.center)
        return self.image.get_bounding_rect(min_alpha=40).move(image_rect.topleft)

    def draw(self, screen):


        mouse_pos = pygame.mouse.get_pos()

        self.visible = True
        self.hovered = self.get_hitbox().collidepoint(mouse_pos)

        if self.hovered:
            screen.blit(self.hover_image, self.hover_image.get_rect(center=self.rect.center))
        else:
            screen.blit(self.image, self.image.get_rect(center=self.rect.center))

        if self.text:
            text_surface = self.font.render(
                self.text,
                False,
                self.text_color
            )

            letters = text_surface.get_bounding_rect()
            text_rect = letters.copy()
            text_rect.center = self.rect.center

            screen.blit(text_surface, text_rect, letters)

    def blit(self, screen, position=None):


        if position:
            self.rect.topleft = position

        self.draw(screen)

    def click(self, event):


        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1 and self.visible:

                if self.get_hitbox().collidepoint(event.pos):

                    self.visible = False

                    if self.sound:
                        pygame.mixer.Channel(0).play(self.sound)

                    return True

        return False


class ElevatorPanel:
    def __init__(self):
        self.image = pygame.transform.scale(
            load_image("buttons/elevator_panel.png"), (132, 396)
        )
        self.rect = self.image.get_rect(topleft=(521, 301))
        self.hover_image = pygame.transform.scale(
            load_image("buttons/elevator_light.png"), (92, 92)
        )
        self.light = self.hover_image.copy()
        self.light.set_alpha(175)
        self.sound = load_sound("audio/дзынь.mp3")
        self.active = None
        self.visible = False

        self.rects = {}
        self.numbers = {}
        colors = {
            "normal": (137, 153, 168),
            "active": (255, 203, 115),
            "hover": (255, 251, 226)
        }
        font = pygame.font.Font("fonts/PixCyrillic.ttf", 48)

        for floor, y in ((1, 302), (2, 198), (3, 92)):
            rect = pygame.Rect(0, 0, 84, 84)
            rect.center = (self.rect.centerx, self.rect.top + y)
            self.rects[floor] = rect

            for state, color in colors.items():
                number = font.render(str(floor), False, color)
                self.numbers[floor, state] = number.subsurface(number.get_bounding_rect())

    def over_button(self, floor, position):
        rect = self.rects[floor]
        x = position[0] - rect.centerx
        y = position[1] - rect.centery
        radius = rect.width // 2
        return x * x + y * y <= radius * radius

    def blit(self, screen, active=None):
        self.visible = True
        self.active = active

        screen.blit(self.image, self.rect)

        for floor, rect in self.rects.items():
            state = "normal"

            if active == floor:
                state = "active"
                light = self.light

                if self.over_button(floor, pygame.mouse.get_pos()):
                    state = "hover"
                    light = self.hover_image

                screen.blit(light, light.get_rect(center=rect.center))

            number = self.numbers[floor, state]
            screen.blit(number, number.get_rect(center=rect.center))

    def click(self, event, floor):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.visible and floor in self.rects and self.active == floor:
                if not self.over_button(floor, event.pos):
                    return False

                self.visible = False
                pygame.mixer.Channel(0).play(self.sound)
                return True

        return False
