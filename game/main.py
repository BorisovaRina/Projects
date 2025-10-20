import asyncio
import pygame
import numpy as np
from math import cos, sin, radians, pi, sqrt, atan2
import time
import platform
import random
import os

# Инициализация Pygame
pygame.init()

# Настройки экрана
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Одинокая пыльная розетка")

# Цвета
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (100, 100, 100)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
LIGHT_GRAY = (150, 150, 150)
PINK = (255, 105, 180)
CYAN = (0, 255, 255)

# Шрифт для текста
font = pygame.font.SysFont("arial", 36)
char_info_font = pygame.font.SysFont("arial", 30)
error_font = pygame.font.SysFont("arial", 20)

# Персонажи
CHARACTERS = {
    "Юджин": {
        "color": BLUE,
        "ability": "listen",
        "ability_desc": "Прислушаться (X): Подсвечивает врага",
        "sprite": None
    },
    "Хейзел": {
        "color": PINK,
        "ability": "sprint",
        "ability_desc": "Ускорение (Shift): Увеличивает скорость",
        "sprite": None
    },
    "Рина": {
        "color": CYAN,
        "ability": "see_through",
        "ability_desc": "Прозрение (X): Видит через стены 3 сек",
        "sprite": None
    }
}


# Класс для спрайтов персонажей
class CharacterSprite:
    def __init__(self, name, x, y):
        self.name = name
        if name in char_sprites_images:
            try:
                self.image = pygame.transform.scale(char_sprites_images[name], (100, 100))
            except Exception:
                self.image = pygame.Surface((100, 100))
                self.image.fill(CHARACTERS[name]["color"])
                text = error_font.render(name[:1], True, WHITE)
                self.image.blit(text, (40, 40))
        else:
            self.image = pygame.Surface((100, 100))
            self.image.fill(CHARACTERS[name]["color"])
            text = error_font.render(name[:1], True, WHITE)
            self.image.blit(text, (40, 40))
        self.rect = self.image.get_rect(topleft=(x, y))

    def draw(self):
        screen.blit(self.image, self.rect)

    def check_click(self, pos):
        return self.rect.collidepoint(pos)

    def check_hover(self, pos):
        return self.rect.collidepoint(pos)


# Определение уровней (20x20, 1 = стена, 0 = путь, 2 = выход)
levels = [
    # Уровень 1
    [
        [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 0, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 0, 1],
        [1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1],
        [1, 0, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 0, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 0, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 0, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 0, 1],
        [1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1],
        [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
    ],
    # Уровень 2
    [
        [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 0, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1],
        [1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 0, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 0, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 0, 1, 1, 0, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 1, 1, 1, 0, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 0, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 0, 1],
        [1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1],
        [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
    ],
    [
        [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
        [1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 0, 1, 0, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1],
        [1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 1, 1, 1, 0, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 0, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 1, 1, 1, 0, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 0, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 0, 1],
        [1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1],
        [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
    ],
    # Уровень 4
    [
        [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 0, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 0, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 1, 1, 1, 0, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 0, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 1, 1, 1, 0, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 0, 1],
        [1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1],
        [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
    ],
    # Уровень 5
    [
        [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 0, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1],
        [1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 0, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 0, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 0, 1, 1, 0, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 1, 1, 1, 0, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 0, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 0, 1],
        [1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1],
        [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
    ],
    # Уровень 6
    [
        [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 0, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 0, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 1, 1, 1, 1, 1, 0, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 1, 1, 1, 0, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 0, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 0, 1],
        [1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1],
        [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
    ],
    # Уровень 7
    [
        [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 0, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1],
        [1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 0, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 0, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 0, 1, 1, 0, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 1, 1, 1, 0, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 0, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 0, 1],
        [1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1],
        [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
    ],
    # Уровень 8
    [
        [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 0, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 0, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 1, 1, 1, 1, 1, 0, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 1, 1, 1, 0, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 0, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 0, 1],
        [1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1],
        [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
    ],
    # Уровень 9
    [
        [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 0, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1],
        [1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 0, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 0, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 0, 1, 1, 0, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 1, 1, 1, 0, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 0, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 0, 1],
        [1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1],
        [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
    ],
    # Уровень 10
    [
        [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 0, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 0, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 1, 1, 1, 1, 1, 0, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 1, 1, 1, 0, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 0, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 0, 1],
        [1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1],
        [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
    ]
]

# Цвета стен для каждого уровня
wall_colors = [
    (150, 150, 150),
    (200, 100, 100),
    (100, 200, 100),
    (100, 100, 200),
    (200, 200, 100),
    (150, 100, 200),
    (200, 150, 100),
    (100, 200, 200),
    (200, 100, 200),
    (100, 150, 200)
]

# Цвета врагов для каждого уровня
enemy_colors = [
    (255, 0, 0),
    (255, 165, 0),
    (0, 255, 255),
    (128, 0, 128),
    (0, 128, 0),
    (255, 192, 203),
    (165, 42, 42),
    (75, 0, 130),
    (255, 255, 0),
    (192, 192, 192)
]

# Музыка
music_tracks = [
    {"name": "Фоновая музыка", "sound": pygame.mixer.Sound("music/background_music.mp3")},
    {"name": "Музыка коллекции", "sound": pygame.mixer.Sound("music/collection_music.mp3")},
    {"name": "Приключение", "sound": pygame.mixer.Sound("music/adventure_music.mp3")}
]

# Спрайты
enemy_sprites = []
star_sprite = None
char_sprites_images = {}

# Звезды для каждого уровня
stars = [
    [
        {"x": 5.5, "y": 5.5, "collected": False},
        {"x": 10.5, "y": 10.5, "collected": False},
        {"x": 15.5, "y": 15.5, "collected": False}
    ],
    [
        {"x": 7.5, "y": 3.5, "collected": False},
        {"x": 12.5, "y": 8.5, "collected": False},
        {"x": 16.5, "y": 12.5, "collected": False}
    ],
    [
        {"x": 3.5, "y": 7.5, "collected": False},
        {"x": 9.5, "y": 11.5, "collected": False},
        {"x": 14.5, "y": 4.5, "collected": False}
    ],
    [
        {"x": 6.5, "y": 9.5, "collected": False},
        {"x": 11.5, "y": 5.5, "collected": False},
        {"x": 17.5, "y": 13.5, "collected": False}
    ],
    [
        {"x": 4.5, "y": 6.5, "collected": False},
        {"x": 8.5, "y": 12.5, "collected": False},
        {"x": 15.5, "y": 9.5, "collected": False}
    ],
    [
        {"x": 5.5, "y": 8.5, "collected": False},
        {"x": 10.5, "y": 4.5, "collected": False},
        {"x": 16.5, "y": 11.5, "collected": False}
    ],
    [
        {"x": 7.5, "y": 5.5, "collected": False},
        {"x": 12.5, "y": 10.5, "collected": False},
        {"x": 14.5, "y": 6.5, "collected": False}
    ],
    [
        {"x": 3.5, "y": 9.5, "collected": False},
        {"x": 9.5, "y": 5.5, "collected": False},
        {"x": 17.5, "y": 12.5, "collected": False}
    ],
    [
        {"x": 6.5, "y": 7.5, "collected": False},
        {"x": 11.5, "y": 11.5, "collected": False},
        {"x": 15.5, "y": 4.5, "collected": False}
    ],
    [
        {"x": 4.5, "y": 8.5, "collected": False},
        {"x": 8.5, "y": 4.5, "collected": False},
        {"x": 16.5, "y": 10.5, "collected": False}
    ]
]

# Глобальные переменные
current_state = "menu"
current_level = 0
last_level = 0
has_played = False
player_x = 1.5
player_y = 1.5
player_angle = 0.0
enemy_x = 0
enemy_y = 0
enemy_speed = 0.05
FOV = 60
SPEED = 0.1
ROTATION_SPEED = 3.0
MAP_SIZE = 20
TILE_SIZE = 1.0
NUM_RAYS = SCREEN_WIDTH // 2
RAY_ANGLE_STEP = FOV / NUM_RAYS
MAX_DEPTH = 20
running = True
level_start_time = 0
level_end_time = 0
selected_character = None
chosen_character = None
selected_music = 0
music_playing = False
listen_mode = False
listen_timer = 0
sprint_active = False
sprint_timer = 0
sprint_cooldown = 0
see_through_mode = False
see_through_timer = 0
see_through_cooldown = 0
char_sprites = []
cursor_visible = True
collected_stars = [0] * 10
unlocked_levels = [True] + [False] * 9


def setup():
    global running, enemy_sprites, star_sprite, char_sprites_images, music_playing, char_sprites
    running = True
    pygame.mouse.set_visible(True)

    # Загрузка спрайтов
    try:
        enemy_sprites.extend([
            pygame.image.load(f"sprites/enemy.jpg").convert_alpha()
            for i in range(10)
        ])
    except pygame.error:
        pass

    try:
        star_sprite = pygame.image.load("sprites/star.png").convert_alpha()
    except pygame.error:
        pass

    char_sprites_images = {}
    for char_name, sprite_file in [
        ("Юджин", "sprites/eugene.png"),
        ("Хейзел", "sprites/hazel.png"),
        ("Рина", "sprites/rina.png")
    ]:
        if os.path.exists(sprite_file):
            try:
                char_sprites_images[char_name] = pygame.image.load(sprite_file).convert_alpha()
            except pygame.error:
                pass

    # Создание спрайтов персонажей
    char_sprites = [
        CharacterSprite("Юджин", 150, 150),
        CharacterSprite("Хейзел", 350, 150),
        CharacterSprite("Рина", 550, 150)
    ]

    # Запуск фонового трека
    if not music_playing:
        try:
            music_tracks[0]["sound"].play(-1)
            music_playing = True
        except pygame.error:
            pass


def spawn_enemy(maze):
    while True:
        x = random.randint(1, MAP_SIZE - 2) + 0.5
        y = random.randint(1, MAP_SIZE - 2) + 0.5
        if maze[int(y)][int(x)] == 0 and (abs(x - player_x) > 2 or abs(y - player_y) > 2):
            return x, y


def spawn_stars():
    global stars, collected_stars
    for level in range(len(stars)):
        for star in stars[level]:
            if isinstance(star, dict) and "collected" in star:
                star["collected"] = False
    collected_stars[:] = [0] * 10


def collect_stars():
    global collected_stars
    for star in stars[current_level]:
        if isinstance(star, dict) and not star.get("collected", True):
            distance = sqrt((player_x - star["x"]) ** 2 + (player_y - star["y"]) ** 2)
            if distance < 0.5:
                star["collected"] = True
                collected_stars[current_level] += 1


def check_level_unlock():
    global unlocked_levels
    for i in range(1, 10):
        if collected_stars[i - 1] >= 2:
            unlocked_levels[i] = True


def move_enemy(maze):
    global enemy_x, enemy_y
    dx = player_x - enemy_x
    dy = player_y - enemy_y
    distance = sqrt(dx ** 2 + dy ** 2)
    if distance > 0:
        dx /= distance
        dy /= distance
        new_x = enemy_x + dx * enemy_speed
        new_y = enemy_y + dy * enemy_speed
        if (0 < new_x < MAP_SIZE * TILE_SIZE and
                0 < new_y < MAP_SIZE * TILE_SIZE and
                maze[int(new_y)][int(new_x)] != 1):
            enemy_x, enemy_y = new_x, new_y
        else:
            new_x = enemy_x + dx * enemy_speed
            if (0 < new_x < MAP_SIZE * TILE_SIZE and
                    maze[int(enemy_y)][int(new_x)] != 1):
                enemy_x = new_x
            new_y = enemy_y + dy * enemy_speed
            if (0 < new_y < MAP_SIZE * TILE_SIZE and
                    maze[int(new_y)][int(enemy_x)] != 1):
                enemy_y = new_y


def check_collision():
    distance = sqrt((player_x - enemy_x) ** 2 + (player_y - enemy_y) ** 2)
    return distance < 0.5


def cast_ray(x, y, angle, maze):
    sin_a = sin(radians(angle))
    cos_a = cos(radians(angle))
    step_size = 0.01
    distance = 0
    while distance < MAX_DEPTH:
        ray_x = x + distance * cos_a
        ray_y = y + distance * sin_a
        map_x = int(ray_x // TILE_SIZE)
        map_y = int(ray_y // TILE_SIZE)
        if 0 <= map_x < MAP_SIZE and 0 <= map_y < MAP_SIZE:
            if maze[map_y][map_x] == 1:
                return distance, map_x, map_y
        else:
            return MAX_DEPTH, None, None
        distance += step_size
    return MAX_DEPTH, None, None

def is_visible(start_x, start_y, target_x, target_y, maze):
    dx = target_x - start_x
    dy = target_y - start_y
    distance = sqrt(dx ** 2 + dy ** 2)
    if distance == 0:
        return False
    angle = atan2(dy, dx) * 180 / pi
    sin_a = sin(radians(angle))
    cos_a = cos(radians(angle))
    step_size = 0.01
    current_distance = 0
    while current_distance < distance:
        ray_x = start_x + current_distance * cos_a
        ray_y = start_y + current_distance * sin_a
        map_x = int(ray_x // TILE_SIZE)
        map_y = int(ray_y // TILE_SIZE)
        if 0 <= map_x < MAP_SIZE and 0 <= map_y < MAP_SIZE:
            if maze[map_y][map_x] == 1:
                return False
        else:
            return False
        current_distance += step_size
    return True

def render_sprites():
    sprite_list = [{"x": enemy_x, "y": enemy_y, "type": "enemy", "color": enemy_colors[current_level]}]
    for star in stars[current_level]:
        if isinstance(star, dict) and not star.get("collected", True):
            sprite_list.append({"x": star["x"], "y": star["y"], "type": "star", "color": YELLOW})

    sprite_list.sort(key=lambda s: -sqrt((s["x"] - player_x) ** 2 + (s["y"] - player_y) ** 2))

    for sprite in sprite_list:
        if not see_through_mode and not is_visible(player_x, player_y, sprite["x"], sprite["y"], levels[current_level]):
            continue

        dx = sprite["x"] - player_x
        dy = sprite["y"] - player_y
        distance = sqrt(dx ** 2 + dy ** 2)
        if distance < 0.5 or distance > MAX_DEPTH:
            continue

        theta = atan2(dy, dx) * 180 / pi
        delta_angle = theta - player_angle
        if delta_angle > 180:
            delta_angle -= 360
        if delta_angle < -180:
            delta_angle += 360

        if abs(delta_angle) > FOV / 2:
            continue

        screen_x = SCREEN_WIDTH / 2 + (delta_angle / (FOV / 2)) * (SCREEN_WIDTH / 2)
        sprite_size = (SCREEN_HEIGHT / distance) * 1.5
        sprite_height = min(sprite_size, SCREEN_HEIGHT)
        sprite_width = sprite_height * 0.5

        top = SCREEN_HEIGHT / 2 - sprite_height / 2
        left = screen_x - sprite_width / 2

        if sprite["type"] == "enemy":
            if enemy_sprites and len(enemy_sprites) > current_level:
                scaled_sprite = pygame.transform.scale(enemy_sprites[current_level],
                                                       (int(sprite_width), int(sprite_height)))
                screen.blit(scaled_sprite, (left, top))
            else:
                points = [(screen_x, top), (left, top + sprite_height), (left + sprite_width, top + sprite_height)]
                pygame.draw.polygon(screen, sprite["color"], points)
        elif sprite["type"] == "star":
            if star_sprite:
                scaled_sprite = pygame.transform.scale(star_sprite, (int(sprite_width), int(sprite_height)))
                screen.blit(scaled_sprite, (left, top))
            else:
                pygame.draw.ellipse(screen, sprite["color"], (left, top, sprite_width, sprite_height))

    return sprite_list

def render_game():
    screen.fill(BLACK)
    maze = levels[current_level]
    for i in range(NUM_RAYS):
        ray_angle = player_angle - FOV / 2 + i * RAY_ANGLE_STEP
        distance, hit_x, hit_y = cast_ray(player_x, player_y, ray_angle, maze)
        distance *= cos(radians(ray_angle - player_angle))
        wall_height = (SCREEN_HEIGHT / (distance + 0.0001)) * 1.5
        wall_top = max(0, SCREEN_HEIGHT / 2 - wall_height / 2)
        wall_bottom = min(SCREEN_HEIGHT, SCREEN_HEIGHT / 2 + wall_height / 2)
        color = tuple(min(255, int(c / (distance + 0.5))) for c in wall_colors[current_level])
        pygame.draw.line(screen, color, (i * 2, wall_top), (i * 2, wall_bottom), 2)

    render_sprites()

    minimap_scale = 3
    minimap_radius = 7
    for y in range(MAP_SIZE):
        for x in range(MAP_SIZE):
            if sqrt((x - player_x) ** 2 + (y - player_y) ** 2) <= minimap_radius:
                if maze[y][x] == 1:
                    color = WHITE
                elif maze[y][x] == 2:
                    color = GREEN
                else:
                    color = BLACK
                pygame.draw.rect(screen, color,
                                 (x * minimap_scale, y * minimap_scale,
                                  minimap_scale - 1, minimap_scale - 1))

    px = int(player_x * minimap_scale)
    py = int(player_y * minimap_scale)
    pygame.draw.circle(screen, CHARACTERS[chosen_character]["color"], (px, py), 3)
    line_end_x = px + 10 * cos(radians(player_angle))
    line_end_y = py + 10 * sin(radians(player_angle))
    pygame.draw.line(screen, CHARACTERS[chosen_character]["color"], (px, py), (line_end_x, line_end_y))

    if sqrt((enemy_x - player_x) ** 2 + (enemy_y - player_y) ** 2) <= minimap_radius:
        ex = int(enemy_x * minimap_scale)
        ey = int(enemy_y * minimap_scale)
        enemy_color = enemy_colors[current_level]
        if (listen_mode and chosen_character == "Юджин") or (see_through_mode and chosen_character == "Рина"):
            enemy_color = YELLOW if int(time.time() * 2) % 2 == 0 else enemy_colors[current_level]
        points = [(ex, ey - 3), (ex - 3, ey + 3), (ex + 3, ey + 3)]
        pygame.draw.polygon(screen, enemy_color, points)

    for star in stars[current_level]:
        if isinstance(star, dict) and not star.get("collected", True) and sqrt(
                (star["x"] - player_x) ** 2 + (star["y"] - player_y) ** 2) <= minimap_radius:
            sx = int(star["x"] * minimap_scale)
            sy = int(star["y"] * minimap_scale)
            pygame.draw.circle(screen, YELLOW, (sx, sy), 2)

    elapsed_time = time.time() - level_start_time
    time_text = font.render(f"Время: {int(elapsed_time)} сек", True, WHITE)
    stars_text = font.render(f"Звезды: {collected_stars[current_level]}/3", True, YELLOW)
    screen.blit(time_text, (SCREEN_WIDTH - 200, 10))
    screen.blit(stars_text, (SCREEN_WIDTH - 200, 50))

    pygame.display.flip()

def render_menu():
    screen.fill(BLACK)
    title = font.render("Одинокая пыльная розетка", True, WHITE)
    title_rect = title.get_rect(center=(SCREEN_WIDTH // 2, 100))
    continue_btn = font.render("Продолжить", True, WHITE)
    select_level_btn = font.render("Выбрать уровень", True, WHITE)
    settings_btn = font.render("Настройки", True, WHITE)
    exit_btn = font.render("Выход", True, WHITE)
    screen.blit(title, title_rect)
    if has_played:
        screen.blit(continue_btn, (SCREEN_WIDTH // 2 - continue_btn.get_width() // 2, 200))
        screen.blit(select_level_btn, (SCREEN_WIDTH // 2 - select_level_btn.get_width() // 2, 250))
        screen.blit(settings_btn, (SCREEN_WIDTH // 2 - settings_btn.get_width() // 2, 300))
        screen.blit(exit_btn, (SCREEN_WIDTH // 2 - exit_btn.get_width() // 2, 350))
    else:
        screen.blit(select_level_btn, (SCREEN_WIDTH // 2 - select_level_btn.get_width() // 2, 200))
        screen.blit(settings_btn, (SCREEN_WIDTH // 2 - settings_btn.get_width() // 2, 250))
        screen.blit(exit_btn, (SCREEN_WIDTH // 2 - exit_btn.get_width() // 2, 300))
    pygame.display.flip()
    return title_rect

def render_level_select():
    screen.fill(BLACK)
    title = font.render("Выберите уровень", True, WHITE)
    screen.blit(title, (SCREEN_WIDTH // 2 - title.get_width() // 2, 50))
    for i in range(10):
        level_text = font.render(f"Уровень {i + 1}", True, WHITE if unlocked_levels[i] else GRAY)
        screen.blit(level_text, (SCREEN_WIDTH // 2 - level_text.get_width() // 2, 100 + i * 50))
    back_btn = font.render("Назад", True, WHITE)
    screen.blit(back_btn, (SCREEN_WIDTH // 2 - back_btn.get_width() // 2, 100 + 10 * 50))
    pygame.display.flip()

def render_char_select():
    screen.fill(BLACK)
    text = font.render("Выберите персонажа", True, WHITE)
    screen.blit(text, (SCREEN_WIDTH // 2 - text.get_width() // 2, 50))

    if not char_sprites_images:
        error_text = error_font.render("Спрайты персонажей не загружены! Проверьте папку sprites/", True, RED)
        screen.blit(error_text, (SCREEN_WIDTH // 2 - error_text.get_width() // 2, SCREEN_HEIGHT - 30))

    for char in char_sprites:
        char.draw()
        char_name = font.render(char.name, True, WHITE)
        screen.blit(char_name, (char.rect.x + 10, char.rect.y + 110))
        if char.check_hover(pygame.mouse.get_pos()):
            stats_box = pygame.Rect(50, SCREEN_HEIGHT - 150, SCREEN_WIDTH - 100, 100)
            pygame.draw.rect(screen, GRAY, stats_box)
            pygame.draw.rect(screen, WHITE, stats_box, 2)
            stats = CHARACTERS[char.name]
            ability_text = char_info_font.render(f"Способность: {stats['ability_desc']}", True, WHITE)
            screen.blit(ability_text, (60, SCREEN_HEIGHT - 140))
    pygame.display.flip()

def render_char_confirm():
    screen.fill(BLACK)
    text = font.render(f"Подтвердить выбор: {selected_character}?", True, WHITE)
    confirm_btn = font.render("Подтвердить", True, WHITE)
    cancel_btn = font.render("Отмена", True, WHITE)

    confirm_pos = (SCREEN_WIDTH // 2 - confirm_btn.get_width() - 20, SCREEN_HEIGHT // 2 + 50)
    cancel_pos = (SCREEN_WIDTH // 2 + 20, SCREEN_HEIGHT // 2 + 50)
    confirm_rect = confirm_btn.get_rect(topleft=confirm_pos)
    cancel_rect = cancel_btn.get_rect(topleft=cancel_pos)

    screen.blit(text, (SCREEN_WIDTH // 2 - text.get_width() // 2, SCREEN_HEIGHT // 2 - 50))
    screen.blit(confirm_btn, (confirm_pos))
    screen.blit(cancel_btn, (cancel_pos))

    pygame.draw.rect(screen, GREEN, confirm_rect, 2)
    pygame.draw.rect(screen, RED, cancel_rect, 2)

    pygame.display.flip()
    return confirm_rect, cancel_rect

def render_settings():
    screen.fill(BLACK)
    title = font.render("Настройки", True, WHITE)
    music_title = font.render("Выберите музыку:", True, WHITE)
    char_title = font.render("Выберите персонажа:", True, WHITE)
    screen.blit(title, (SCREEN_WIDTH // 2 - title.get_width() // 2, 50))
    screen.blit(music_title, (SCREEN_WIDTH // 2 - music_title.get_width() // 2, 100))
    for i, track in enumerate(music_tracks):
        track_text = font.render(track["name"], True, YELLOW if i == selected_music else WHITE)
        screen.blit(track_text, (SCREEN_WIDTH // 2 - track_text.get_width() // 2, 150 + i * 50))
    screen.blit(char_title, (SCREEN_WIDTH // 2 - char_title.get_width() // 2, 300))
    char_names = list(CHARACTERS.keys())
    for i, name in enumerate(char_names):
        char_text = font.render(name, True, YELLOW if name == chosen_character else WHITE)
        screen.blit(char_text, (SCREEN_WIDTH // 2 - char_text.get_width() // 2, 350 + i * 50))
    back_btn = font.render("Назад", True, WHITE)
    screen.blit(back_btn, (SCREEN_WIDTH // 2 - back_btn.get_width() // 2, 500))
    pygame.display.flip()


def render_level_complete():
    screen.fill(BLACK)
    elapsed_time = level_end_time - level_start_time
    complete_text = font.render("Уровень пройден!", True, WHITE)
    time_text = font.render(f"Время: {int(elapsed_time)} сек", True, WHITE)
    stars_text = font.render(f"Звезды: {collected_stars[current_level]}/3", True, YELLOW)
    next_btn = font.render("Следующий уровень", True, WHITE)
    menu_btn = font.render("В меню", True, WHITE)
    screen.blit(complete_text, (SCREEN_WIDTH // 2 - complete_text.get_width() // 2, 200))
    screen.blit(time_text, (SCREEN_WIDTH // 2 - time_text.get_width() // 2, 250))
    screen.blit(stars_text, (SCREEN_WIDTH // 2 - stars_text.get_width() // 2, 300))
    screen.blit(next_btn, (SCREEN_WIDTH // 2 - next_btn.get_width() // 2, 350))
    screen.blit(menu_btn, (SCREEN_WIDTH // 2 - menu_btn.get_width() // 2, 400))
    pygame.display.flip()


def render_death():
    screen.fill(BLACK)
    death_text = font.render("Не переживайте, вы умерли в адских муках!", True, WHITE)
    retry_btn = font.render("Начать заново", True, WHITE)
    menu_btn = font.render("В меню", True, WHITE)
    screen.blit(death_text, (SCREEN_WIDTH // 2 - death_text.get_width() // 2, 200))
    screen.blit(retry_btn, (SCREEN_WIDTH // 2 - retry_btn.get_width() // 2, 300))
    screen.blit(menu_btn, (SCREEN_WIDTH // 2 - menu_btn.get_width() // 2, 350))
    pygame.display.flip()


def render_pause():
    screen.fill(BLACK)
    pause_text = font.render("Пауза", True, WHITE)
    continue_btn = font.render("Продолжить", True, WHITE)
    settings_btn = font.render("Настройки", True, WHITE)
    screen.blit(pause_text, (SCREEN_WIDTH // 2 - pause_text.get_width() // 2, 200))
    screen.blit(continue_btn, (SCREEN_WIDTH // 2 - continue_btn.get_width() // 2, 300))
    screen.blit(settings_btn, (SCREEN_WIDTH // 2 - settings_btn.get_width() // 2, 350))
    pygame.display.flip()


def update_loop():
    global current_state, player_x, player_y, player_angle, enemy_x, enemy_y, current_level, last_level, has_played
    global level_start_time, level_end_time, selected_character, chosen_character, selected_music, music_playing, running
    global listen_mode, listen_timer, sprint_active, sprint_timer, sprint_cooldown, see_through_mode, see_through_timer
    global see_through_cooldown, cursor_visible

    for event in pygame.event.get():
        if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
            if music_playing:
                music_tracks[selected_music]["sound"].stop()
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_TAB and current_state == "game":
                current_state = "paused"
                pygame.mouse.set_visible(True)
                pygame.event.set_grab(False)
                if music_playing:
                    music_tracks[selected_music]["sound"].stop()
                    music_playing = False
            elif event.key == pygame.K_q:
                cursor_visible = not cursor_visible
                pygame.mouse.set_visible(cursor_visible)

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            mouse_pos = event.pos
            if current_state == "menu":
                title_rect = render_menu()
                if SCREEN_WIDTH // 2 - 50 < mouse_pos[0] < SCREEN_WIDTH // 2 + 50:
                    if has_played:
                        if 200 < mouse_pos[1] < 230:
                            if chosen_character:
                                current_level = last_level
                                player_x, player_y = 1.5, 1.5
                                player_angle = 0.0
                                enemy_x, enemy_y = spawn_enemy(levels[current_level])
                                spawn_stars()
                                level_start_time = time.time()
                                current_state = "game"
                                pygame.mouse.set_visible(False)
                                pygame.event.set_grab(True)
                            else:
                                current_state = "char_select"
                        elif 250 < mouse_pos[1] < 280:
                            current_state = "level_select"
                        elif 300 < mouse_pos[1] < 330:
                            current_state = "settings"
                        elif 350 < mouse_pos[1] < 380:
                            if music_playing:
                                music_tracks[selected_music]["sound"].stop()
                            running = False
                    else:
                        if 200 < mouse_pos[1] < 230:
                            current_state = "level_select"
                        elif 250 < mouse_pos[1] < 280:
                            current_state = "settings"
                        elif 300 < mouse_pos[1] < 330:
                            if music_playing:
                                music_tracks[selected_music]["sound"].stop()
                            running = False
            elif current_state == "level_select":
                for i in range(10):
                    if SCREEN_WIDTH // 2 - 50 < mouse_pos[0] < SCREEN_WIDTH // 2 + 50 and 100 + i * 50 < mouse_pos[
                        1] < 130 + i * 50:
                        if unlocked_levels[i] and len(levels[i]) > 0:
                            current_level = i
                            last_level = i
                            has_played = True
                            if chosen_character is None:
                                current_state = "char_select"
                            else:
                                player_x, player_y = 1.5, 1.5
                                player_angle = 0.0
                                enemy_x, enemy_y = spawn_enemy(levels[current_level])
                                spawn_stars()
                                level_start_time = time.time()
                                current_state = "game"
                                pygame.mouse.set_visible(False)
                                pygame.event.set_grab(True)
                if SCREEN_WIDTH // 2 - 50 < mouse_pos[0] < SCREEN_WIDTH // 2 + 50 and 600 < mouse_pos[1] < 630:
                    current_state = "menu"
            elif current_state == "char_select":
                for char in char_sprites:
                    if char.check_click(mouse_pos):
                        selected_character = char.name
                        current_state = "char_confirm"
            elif current_state == "char_confirm":
                confirm_rect, cancel_rect = render_char_confirm()
                if confirm_rect.collidepoint(mouse_pos):
                    chosen_character = selected_character
                    player_x, player_y = 1.5, 1.5
                    player_angle = 0.0
                    enemy_x, enemy_y = spawn_enemy(levels[current_level])
                    spawn_stars()
                    level_start_time = time.time()
                    current_state = "game"
                    pygame.mouse.set_visible(False)
                    pygame.event.set_grab(True)
                elif cancel_rect.collidepoint(mouse_pos):
                    current_state = "char_select"
                    selected_character = None
            elif current_state == "settings":
                for i in range(len(music_tracks)):
                    if SCREEN_WIDTH // 2 - 50 < mouse_pos[0] < SCREEN_WIDTH // 2 + 50 and 150 + i * 50 < mouse_pos[
                        1] < 180 + i * 50:
                        if music_playing:
                            music_tracks[selected_music]["sound"].stop()
                        selected_music = i
                        music_tracks[selected_music]["sound"].play(-1)
                        music_playing = True
                char_names = list(CHARACTERS.keys())
                for i, name in enumerate(char_names):
                    if SCREEN_WIDTH // 2 - 50 < mouse_pos[0] < SCREEN_WIDTH // 2 + 50 and 350 + i * 50 < mouse_pos[
                        1] < 380 + i * 50:
                        chosen_character = name
                if SCREEN_WIDTH // 2 - 50 < mouse_pos[0] < SCREEN_WIDTH // 2 + 50 and 500 < mouse_pos[1] < 530:
                    current_state = "menu"
            elif current_state == "level_complete":
                if SCREEN_WIDTH // 2 - 100 < mouse_pos[0] < SCREEN_WIDTH // 2 + 100:
                    if 350 < mouse_pos[1] < 380 and current_level < len(levels) - 1 and unlocked_levels[
                        current_level + 1] and len(levels[current_level + 1]) > 0:
                        current_level += 1
                        last_level = current_level
                        has_played = True
                        player_x, player_y = 1.5, 1.5
                        player_angle = 0.0
                        enemy_x, enemy_y = spawn_enemy(levels[current_level])
                        spawn_stars()
                        level_start_time = time.time()
                        current_state = "game"
                        pygame.mouse.set_visible(False)
                        pygame.event.set_grab(True)
                    elif 400 < mouse_pos[1] < 430:
                        current_state = "menu"
                        pygame.mouse.set_visible(True)
                        pygame.event.set_grab(False)
            elif current_state == "death":
                if SCREEN_WIDTH // 2 - 100 < mouse_pos[0] < SCREEN_WIDTH // 2 + 100:
                    if 300 < mouse_pos[1] < 330:
                        player_x, player_y = 1.5, 1.5
                        player_angle = 0.0
                        enemy_x, enemy_y = spawn_enemy(levels[current_level])
                        spawn_stars()
                        level_start_time = time.time()
                        current_state = "game"
                        pygame.mouse.set_visible(False)
                        pygame.event.set_grab(True)
                    elif 350 < mouse_pos[1] < 380:
                        current_state = "menu"
                        pygame.mouse.set_visible(True)
                        pygame.event.set_grab(False)
            elif current_state == "paused":
                if SCREEN_WIDTH // 2 - 100 < mouse_pos[0] < SCREEN_WIDTH // 2 + 100:
                    if 300 < mouse_pos[1] < 330:
                        current_state = "game"
                        pygame.mouse.set_visible(False)
                        pygame.event.set_grab(True)
                    elif 350 < mouse_pos[1] < 380:
                        current_state = "settings"

    if current_state == "game":
        keys = pygame.key.get_pressed()
        new_x, new_y = player_x, player_y
        current_speed = SPEED

        if chosen_character == "Юджин" and keys[pygame.K_x]:
            listen_mode = True
            listen_timer = time.time() + 5
        if listen_mode and time.time() > listen_timer:
            listen_mode = False

        if chosen_character == "Хейзел" and keys[pygame.K_LSHIFT] and not sprint_active and sprint_cooldown <= 0:
            sprint_active = True
            sprint_timer = time.time() + 2
            sprint_cooldown = 10
        if sprint_active:
            current_speed *= 1.5
            if time.time() > sprint_timer:
                sprint_active = False
        if sprint_cooldown > 0:
            sprint_cooldown -= 1 / 60

        if chosen_character == "Рина" and keys[pygame.K_x] and not see_through_mode and see_through_cooldown <= 0:
            see_through_mode = True
            see_through_timer = time.time() + 3
            see_through_cooldown = 10
        if see_through_mode and time.time() > see_through_timer:
            see_through_mode = False
        if see_through_cooldown > 0:
            see_through_cooldown -= 1 / 60

        if keys[pygame.K_w]:
            new_x += current_speed * cos(radians(player_angle))
            new_y += current_speed * sin(radians(player_angle))
        if keys[pygame.K_s]:
            new_x -= current_speed * cos(radians(player_angle))
            new_y -= current_speed * sin(radians(player_angle))
        if keys[pygame.K_a]:
            new_x += current_speed * cos(radians(player_angle - 90))
            new_y += current_speed * sin(radians(player_angle - 90))
        if keys[pygame.K_d]:
            new_x += current_speed * cos(radians(player_angle + 90))
            new_y += current_speed * sin(radians(player_angle + 90))

        maze = levels[current_level]
        if (0 < new_x < MAP_SIZE * TILE_SIZE and
                0 < new_y < MAP_SIZE * TILE_SIZE and
                maze[int(new_y)][int(new_x)] != 1):
            player_x, player_y = new_x, new_y

        move_enemy(maze)
        collect_stars()
        check_level_unlock()

        if check_collision():
            current_state = "death"
            pygame.mouse.set_visible(True)
            pygame.event.set_grab(False)
            if music_playing:
                music_tracks[selected_music]["sound"].stop()
                music_playing = False

        if maze[int(player_y)][int(player_x)] == 2:
            level_end_time = time.time()
            current_state = "level_complete"
            pygame.mouse.set_visible(True)
            pygame.event.set_grab(False)
            if music_playing:
                music_tracks[selected_music]["sound"].stop()
                music_playing = False

        mouse_dx, _ = pygame.mouse.get_rel()
        player_angle += mouse_dx * ROTATION_SPEED / 10
        player_angle %= 360

        if not music_playing:
            selected_music = current_level % len(music_tracks)
            music_tracks[selected_music]["sound"].play(-1)
            music_playing = True

        render_game()
    elif current_state == "menu":
        render_menu()
    elif current_state == "level_select":
        render_level_select()
    elif current_state == "char_select":
        render_char_select()
    elif current_state == "char_confirm":
        render_char_confirm()
    elif current_state == "settings":
        render_settings()
    elif current_state == "level_complete":
        render_level_complete()
    elif current_state == "death":
        render_death()
    elif current_state == "paused":
        render_pause()


async def main():
    setup()
    while running:
        update_loop()
        await asyncio.sleep(1.0 / 60)
    pygame.quit()


if platform.system() == "Emscripten":
    asyncio.ensure_future(main())
else:
    if __name__ == "__main__":
        asyncio.run(main())