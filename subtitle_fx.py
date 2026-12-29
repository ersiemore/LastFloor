import json
import pygame


with open("subtitles.json", encoding="utf-8") as subtitle_file:
    subtitle_tracks = json.load(subtitle_file)

active_subtitles = {}
panels = {}


def load_panels():
    for name in ("subtitle_1_wide", "subtitle_2_wide", "subtitle_3_wide", "subtitle_4_wide", "cursor"):
        panels[name] = pygame.image.load(f"ui/panels/{name}.png").convert_alpha()


def shift_time(pause_time):
    for subtitle in active_subtitles.values():
        subtitle["start"] += pause_time


def play_voice(
    channel, sound, subtitle_key, speaker, loops=0, show_subtitles=True
):
    channel.play(sound, loops=loops)
    segments = subtitle_tracks.get(subtitle_key, [])

    if show_subtitles and segments:
        active_subtitles[id(channel)] = {
            "channel": channel,
            "segments": segments,
            "speaker": speaker,
            "start": pygame.time.get_ticks(),
            "length": sound.get_length(),
            "loop": loops != 0
        }
    else:
        active_subtitles.pop(id(channel), None)


def draw_subtitles(screen, subtitle_font, subtitle_name_font):
    now = pygame.time.get_ticks()
    panel_offset = 0

    for channel_id in list(active_subtitles):
        subtitle = active_subtitles[channel_id]

        if not subtitle["channel"].get_busy():
            del active_subtitles[channel_id]
            continue

        elapsed = (now - subtitle["start"]) / 1000
        if subtitle["loop"] and subtitle["length"] > 0:
            elapsed %= subtitle["length"]

        current_segment = None
        for segment in subtitle["segments"]:
            if segment["start"] <= elapsed < segment["end"]:
                current_segment = segment
                break

        last_segment = subtitle["segments"][-1]
        if not subtitle["loop"] and elapsed >= last_segment["end"]:
            current_segment = last_segment

        if current_segment is None:
            continue

        end_time = min(current_segment["end"], subtitle["length"])
        segment_length = max((end_time - current_segment["start"]) * 0.75, 0.01)
        progress = min((elapsed - current_segment["start"]) / segment_length, 1)
        subtitle_lines = current_segment["text"].split("\n")
        total_chars = len(current_segment["text"].replace("\n", ""))
        visible_chars = int(total_chars * progress)

        panel_height = 154 + (len(subtitle_lines) - 1) * 52
        panel_rect = pygame.Rect(
            42,
            screen.get_height() - panel_height - 42 - panel_offset,
            776,
            panel_height
        )
        screen.blit(panels[f"subtitle_{len(subtitle_lines)}_wide"], panel_rect.topleft)

        name_surface = subtitle_name_font.render(
            subtitle["speaker"], False, (185, 193, 202)
        )
        screen.blit(name_surface, (72, panel_rect.y + 24))

        text_y = panel_rect.y + 64
        remaining_chars = visible_chars

        for line in subtitle_lines:
            line_chars = min(remaining_chars, len(line))
            visible_line = line[:line_chars]
            line_surface = subtitle_font.render(
                visible_line, False, (242, 242, 232)
            )
            screen.blit(line_surface, (72, text_y))

            if remaining_chars <= len(line):
                cursor_x = 72 + line_surface.get_width() + 6
                screen.blit(panels["cursor"], (cursor_x, text_y + 9))
                break

            remaining_chars -= len(line)
            text_y += subtitle_font.get_height()

        panel_offset += panel_height + 12
