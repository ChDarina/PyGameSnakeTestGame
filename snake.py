from object import Object

# Объект змейки
class Snake(Object):
    def __init__(self):
        super().__init__()
        self.length = 1
        self.dir = (0, 0)

