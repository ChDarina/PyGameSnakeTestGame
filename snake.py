from object import Object
from helpers import get_random_position

# Объект змейки
class Snake(Object):
    def __init__(self):
        super().__init__(get_random_position())
        self.length = 1
        self.dir = (0, 0)

