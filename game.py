import curses
import time
import random
import copy
from tetromino import Tetromino

GAME_WIDTH = 10
GAME_HEIGHT = 20
FPS = 60
FALL_SPEED = 1
DEFAULT_Y = 0.0
DEFAULT_X = GAME_WIDTH / 2


class Game:
    def __init__(self, stdscr: curses.window):
        self.width = GAME_WIDTH
        self.height = GAME_HEIGHT
        self.win = curses.newwin(
            self.height + 1,
            self.width + 1,
            0,
            (curses.COLS // 2) - ((self.width + 2) // 2),
        )
        curses.init_pair(1, curses.COLOR_RED, curses.COLOR_RED)
        curses.init_pair(2, curses.COLOR_GREEN, curses.COLOR_GREEN)
        curses.init_pair(3, curses.COLOR_BLUE, curses.COLOR_BLUE)
        curses.init_pair(4, curses.COLOR_MAGENTA, curses.COLOR_MAGENTA)
        self.x = DEFAULT_X
        self.y = DEFAULT_Y
        self.arena = [[0 for _ in range(self.width)] for _ in range(self.height)]
        self.shapes = [
            Tetromino([(0, 0), (0, 1), (1, 1), (1, 2)]),  # Z
            Tetromino([(0, 0), (0, 1), (0, 2), (1, 1)]),  # T
            Tetromino([(0, 0), (1, 0), (2, 0), (2, 1)]),  # L
            Tetromino([(0, 0), (0, 1), (1, 0), (1, 1)]),  # Square
            Tetromino([(0, 0), (0, 1), (0, 2), (0, 3)]),  # Straight
        ]
        self.shapes_bag = copy.deepcopy(self.shapes)
        self.current_shape_index = random.randint(0, len(self.shapes) - 1)
        self.current_shape = self.shapes_bag[self.current_shape_index]
        self.last_time = 0
        self.dt = 0
        self.win.nodelay(True)

    def check_collision(self, y: float, x: float):
        for py, px in self.current_shape.shape:
            target_y = int(y + py)
            target_x = int(x + px)

            if target_y >= GAME_HEIGHT:
                return True
            if target_x >= GAME_WIDTH:
                return True
            if target_x < 1:
                return True

            if self.arena[target_y][target_x] != 0:
                return True
        return False

    def clear_lines(self):
        for row_index, row in enumerate(self.arena):
            playble_area = row[1:]
            if 0 in playble_area:
                continue
            for i in range(row_index, 0, -1):
                if i - 1 > 0:
                    self.arena[i] = self.arena[i - 1]
                else:
                    self.arena[i] = [0 for _ in range(GAME_WIDTH)]

    def rotate_shape(self):
        old_shape_coords = copy.deepcopy(self.current_shape.shape)
        self.current_shape.rotate()
        if self.check_collision(self.y, self.x):
            self.current_shape.shape = old_shape_coords

    def draw_arena(self):
        for row, row_data in enumerate(self.arena):
            for col, _ in enumerate(row_data):
                if self.arena[row][col] != 0:
                    self.win.addch(
                        row, col, "#", curses.color_pair(self.arena[row][col])
                    )

    def draw_ghost_shape(self):
        y = self.y
        # for py, px in self.current_shape:
        while True:
            if not self.check_collision(y + 1, self.x):
                y += 1
            else:
                break
        for py, px in self.current_shape.shape:
            # self.arena[int(self.y + py)][int(self.x + px)] = 1
            self.win.addch(
                int(y + py), int(self.x + px), ".", curses.A_DIM | curses.A_BLINK
            )

    def hard_drop(self):
        y = self.y
        # for py, px in self.current_shape:
        while True:
            if not self.check_collision(y + 1, self.x):
                y += 1
            else:
                break
        # for py, px in self.current_shape:
        # self.arena[int(self.y + py)][int(self.x + px)] = 1
        # self.win.addch(int(y + py), int(self.x + px), "#")
        for py, px in self.current_shape.shape:
            self.arena[int(y + py)][int(self.x + px)] = self.current_shape.color_num
        self.x = DEFAULT_X
        self.y = DEFAULT_Y
        self.shapes_bag.remove(self.shapes_bag[self.current_shape_index])
        if len(self.shapes_bag) <= 0:
            self.shapes_bag = copy.deepcopy(self.shapes)
            random.shuffle(self.shapes_bag)
        self.current_shape_index = random.randint(0, len(self.shapes_bag) - 1)
        self.current_shape = self.shapes_bag[self.current_shape_index]

        self.clear_lines()

    def run(self):
        self.last_time = time.time()
        while True:
            self.dt = time.time() - self.last_time
            self.last_time = time.time()
            # =============== Game Logic Goes Here ===================
            target_y = self.y + (FALL_SPEED * self.dt)
            # We have to go through several stages before approving of this new y coordinate
            if self.check_collision(target_y, self.x):
                # We hit a block, or hit the ground
                for py, px in self.current_shape.shape:
                    self.arena[int(self.y + py)][
                        int(self.x + px)
                    ] = self.current_shape.color_num
                self.x = DEFAULT_X
                self.y = DEFAULT_Y
                self.shapes_bag.remove(self.shapes_bag[self.current_shape_index])
                if len(self.shapes_bag) <= 0:
                    self.shapes_bag = copy.deepcopy(self.shapes)
                    random.shuffle(self.shapes_bag)
                self.current_shape_index = random.randint(0, len(self.shapes_bag) - 1)
                self.current_shape = self.shapes_bag[self.current_shape_index]

                self.clear_lines()
            else:
                self.y = target_y  # Do the move
            # ===============      Game Input      ===================
            c = self.win.getch()
            if c == ord("q"):
                break
            if c == ord("a"):
                target_x = self.x - 1
                if not self.check_collision(self.y, target_x):
                    self.x = target_x
            if c == ord("d"):
                target_x = self.x + 1
                if not self.check_collision(self.y, target_x):
                    self.x = target_x
            if c == ord("s"):
                target_y = self.y + 1
                if not self.check_collision(target_y, self.x):
                    self.y = target_y
            if c == ord("r"):
                self.rotate_shape()
            if c == ord(" "):
                self.hard_drop()
            # ===============     End Game Logic   ===================
            self.win.erase()
            self.win.box()
            self.draw_arena()
            self.draw_ghost_shape()
            # =============== Display Moving Shape ===================
            for py, px in self.current_shape.shape:
                # self.arena[int(self.y + py)][int(self.x + px)] = 1
                self.win.addch(
                    int(self.y + py),
                    int(self.x + px),
                    "#",
                    curses.color_pair(self.current_shape.color_num),
                )
            self.win.noutrefresh()
            curses.doupdate()
            time.sleep(1 / FPS)
