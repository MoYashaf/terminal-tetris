import random


class Tetromino:
    def __init__(self, shape: list[tuple[int, int]]):
        self.shape = shape
        self.color_num = random.randint(1, 4)

    def rotate(self):
        # old_shape = self.shape
        self.shape = [(px, -py) for py, px in self.shape]
        # if self.check_collision(self.y, self.x):
        #     self.current_shape = old_shape
