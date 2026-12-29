import pygame
from imagebutton import ImageButton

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

menu_frame = pygame.transform.scale(buttons["ramka"].image, (600, 840))
