def draw_about(screen, background, frame, return_button, title_font, text_font):
    screen.blit(background, (0, 0))

    frame_rect = frame.get_rect(center=screen.get_rect().center)
    screen.blit(frame, frame_rect)

    title = title_font.render("LAST FLOOR", False, (242, 232, 210))
    screen.blit(title, title.get_rect(center=(screen.get_width() // 2, 300)))

    lines = [
        "Психологический хоррор",
        "про странную поездку",
        "на лифте.",
        "",
        "ЛКМ — взаимодействие",
        "ESC — пауза",
        "",
        "Автор: ersiemore"
    ]

    text_y = 410
    for line in lines:
        text = text_font.render(line, False, (220, 220, 215))
        screen.blit(text, text.get_rect(center=(screen.get_width() // 2, text_y)))
        text_y += 58

    return_button.blit(screen, (60, 60))


def draw_pause(screen, background, overlay, frame, buttons, title_font, text_font):
    screen.blit(background, (0, 0))
    screen.blit(overlay, (0, 0))

    frame_rect = frame.get_rect(center=screen.get_rect().center)
    screen.blit(frame, frame_rect)

    title = title_font.render("ПАУЗА", False, (242, 232, 210))
    screen.blit(title, title.get_rect(center=(screen.get_width() // 2, 330)))

    hint = text_font.render("Игра остановлена", False, (220, 220, 215))
    screen.blit(hint, hint.get_rect(center=(screen.get_width() // 2, 430)))

    buttons["pause_continue"].blit(screen, (760, 535))
    buttons["pause_menu"].blit(screen, (760, 660))

    hint = text_font.render("ESC — продолжить", False, (185, 185, 180))
    screen.blit(hint, hint.get_rect(center=(screen.get_width() // 2, 800)))


def draw_credits(screen, elapsed, title_font, text_font):
    lines = [
        ("LAST FLOOR", title_font),
        ("", text_font),
        ("Кошмар закончился.", text_font),
        ("", text_font),
        ("Автор игры", text_font),
        ("ersiemore", title_font),
        ("", text_font),
        ("Алекс — ты", text_font),
        ("Неизвестная — Юнари", text_font),
        ("Смотритель — Конторка", text_font),
        ("Мужчина с первого этажа", text_font),
        ("Девочка с шариком", text_font),
        ("Мама", text_font),
        ("", text_font),
        ("", text_font),
        ("Спасибо за игру!", title_font)
    ]

    last_y = max(screen.get_height() + 60 + (len(lines) - 1) * 80 - elapsed * 0.09, 520)

    for number, (line, line_font) in enumerate(lines):
        text_y = last_y - (len(lines) - 1 - number) * 80

        if line and -60 < text_y < screen.get_height() + 60:
            text = line_font.render(line, False, (255, 236, 205))
            screen.blit(text, text.get_rect(center=(screen.get_width() // 2, text_y)))
