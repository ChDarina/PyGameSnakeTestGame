import pygame as pg
from helpers import TILE_SIZE, get_random_position

# Базовый объект игры
class Object:
    def __init__(self, center = get_random_position()):
        self.rect = pg.rect.Rect([0, 0, TILE_SIZE - 2, TILE_SIZE - 2])
        self.rect.center = center
