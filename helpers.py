from random import randrange
from sql import DataBase
import pygame as pg

pg.init()

# Константы
WINDOW = 600
FPS = 60
TILE_SIZE = 30
RANGE = (TILE_SIZE // 2, WINDOW - TILE_SIZE // 2, TILE_SIZE)
TIME = 0
TIME_STEP = 110
BASE_FONT = pg.font.Font(None, 32)

# Константы цветов
BACKGROUND_COLOR = (155, 188, 15)
SNAKE_COLOR = (120, 149, 12)
FOOD_COLOR = (15, 56, 15)

# Флаг активности и цвет инпута
input_active = False
input_color = SNAKE_COLOR

# Инициализация объектов
gameScreen = pg.display.set_mode([WINDOW] * 2)
clock = pg.time.Clock()

# Функция для определения координат (X:Y) случайной позиции на игровом поле
get_random_position = lambda: [randrange(*RANGE), randrange(*RANGE)]

# Подключение к базе данных
db = DataBase()
