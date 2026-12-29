import pygame


panels = {}


def load_panels():
    for name in ("hint_wide", "confirm_low", "end"):
        panels[name] = pygame.image.load(f"ui/panels/{name}.png").convert_alpha()


def load_glows(folder, character_frames):
    glows = []

    for number, frame in enumerate(character_frames):
        glow = pygame.image.load(f"{folder}/frame_{number:03}.png").convert_alpha()
        glows.append(pygame.transform.scale(glow, frame.get_size()))

    return glows


def is_over_image(image, image_rect, position):
    if not image_rect.collidepoint(position):
        return False

    x = position[0] - image_rect.x
    y = position[1] - image_rect.y
    return image.get_at((x, y)).a > 40


def draw_hint_panel(screen, center_x, bottom_y, text, hint_font):
    text_surface = hint_font.render(text, False, (255, 230, 185))
    text_rect = text_surface.get_rect(midbottom=(max(center_x, 912), bottom_y))
    panel = panels["hint_wide"]
    panel_rect = panel.get_rect(center=text_rect.center)
    screen.blit(panel, panel_rect.topleft)
    screen.blit(text_surface, text_rect.topleft)


def draw_character_hint(
    screen, hitbox, character_image, character_rect, glow, text, hint_font
):
    if not hitbox.collidepoint(pygame.mouse.get_pos()):
        return

    screen.blit(
        glow,
        character_rect.topleft
    )

    visible_rect = character_image.get_bounding_rect().move(character_rect.topleft)
    draw_hint_panel(
        screen,
        visible_rect.centerx,
        max(50, visible_rect.top - 14),
        text,
        hint_font
    )


def draw_balloon_hint(
    screen, character_rect, glow, text, hint_font
):
    if not is_over_image(glow, character_rect, pygame.mouse.get_pos()):
        return

    screen.blit(
        glow,
        character_rect.topleft
    )
    hitbox = glow.get_bounding_rect().move(character_rect.topleft)
    draw_hint_panel(screen, hitbox.centerx, hitbox.top - 12, text, hint_font)


def draw_balloon_confirmation(
    screen, dark_overlay, buttons, hint_font, title_font
):
    dark_overlay.set_alpha(175)
    screen.blit(dark_overlay, (0, 0))

    panel = panels["confirm_low"]
    panel_rect = panel.get_rect(center=screen.get_rect().center)
    screen.blit(panel, panel_rect.topleft)

    title = title_font.render("ТЫ УВЕРЕН?", False, (255, 230, 185))
    title_rect = title.get_rect(center=(panel_rect.centerx, panel_rect.y + 90))
    screen.blit(title, title_rect)

    warning = hint_font.render(
        "Девочка просила не трогать шарик.", False, (210, 215, 220)
    )
    warning_rect = warning.get_rect(center=(panel_rect.centerx, panel_rect.y + 165))
    screen.blit(warning, warning_rect)

    buttons["confirm_pop"].blit(screen, (panel_rect.x + 110, panel_rect.y + 235))
    buttons["cancel_pop"].blit(screen, (panel_rect.x + 510, panel_rect.y + 235))


def draw_safe_floor_exit(screen, hint_font, show_message):
    if not show_message:
        return

    message = hint_font.render(
        "ДВЕРИ ЗАКРЫЛИСЬ. ШАРИК ОСТАЛСЯ НА ЭТАЖЕ.",
        False,
        (235, 225, 205)
    )
    message_rect = message.get_rect(center=(screen.get_width() // 2, 820))
    screen.blit(message, message_rect)


def draw_end_text(screen, title, text, title_font, text_font):
    panel = panels["end"]
    panel_rect = panel.get_rect(center=(screen.get_width() // 2, 840))
    screen.blit(panel, panel_rect)

    title = title_font.render(title, False, (255, 230, 185))
    screen.blit(title, title.get_rect(center=(panel_rect.centerx, panel_rect.y + 75)))

    text = text_font.render(text, False, (210, 215, 220))
    screen.blit(text, text.get_rect(center=(panel_rect.centerx, panel_rect.y + 135)))
