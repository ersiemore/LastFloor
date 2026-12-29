import pygame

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
