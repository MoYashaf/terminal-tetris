import curses
import time
import random
from game import Game, GAME_WIDTH, GAME_HEIGHT

# GAME_WIDTH = 25
# GAME_HEIGHT = 30
# FPS = 30
# FALL_SPEED = 1
# DEFAULT_Y = 1.0
# DEFAULT_X = GAME_HEIGHT / 2
# CURRENT_SHAPE_WIDTH = 0
# CURRENT_SHAPE_HEIGHT = 0
# CURRENT_SHAPE_INDEX = 0


# def check_collision(y, x, shape, arena):
#     for piece_y, piece_x in shape:
#         target_y = int(y) + piece_y
#         target_x = int(x) + piece_x

#         if target_y >= GAME_HEIGHT - 1:
#             return True
#         if target_x >= GAME_WIDTH - 1:
#             return True
#         if target_x <= 0:
#             return True

#         if arena[target_y][target_x] != 0:
#             return True
#     return False


# def main(stdscr: curses.window):
#     arena = [[0 for _ in range(GAME_WIDTH)] for _ in range(GAME_HEIGHT)]
#     # debug_win = curses.newwin(GAME_HEIGHT + 1, GAME_WIDTH + 1, 0, 0)
#     x = DEFAULT_X
#     y = DEFAULT_Y
#     global CURRENT_SHAPE_HEIGHT, CURRENT_SHAPE_WIDTH, CURRENT_SHAPE_INDEX
#     # z_shape = [[0, 0, 0], [1, 1, 0], [0, 1, 1]]
#     # t_shape = [[0, 0, 0], [1, 1, 1], [0, 1, 0]]
#     # l_shape = [[1, 0, 0], [1, 0, 0], [1, 1, 0]]
#     # square_shape = [[0, 0, 0], [1, 1], [1, 1]]
#     # straight_shape = [
#     #     [1, 0, 0],
#     #     [1, 0, 0],
#     #     [1, 0, 0],
#     #     [1, 0, 0],
#     # ]
#     # shapes_dict = {
#     #     "z": z_shape,
#     #     "t": t_shape,
#     #     "l": l_shape,
#     #     "sqr": square_shape,
#     #     "strght": straight_shape,
#     # }
#     shapes = [
#         [(0, 0), (0, 1), (1, 1), (1, 2)],
#         [(0, 0), (0, 1), (0, 2), (1, 1)],
#         [(0, 0), (0, 1), (1, 0), (1, 1)],
#         [(0, 0), (1, 0), (2, 0), (2, 1)],
#         [(0, 0), (0, 1), (0, 2), (0, 3)],
#     ]
#     if curses.LINES < GAME_HEIGHT or curses.COLS < (curses.COLS // 2 + GAME_WIDTH):
#         print("Terminal window too small!")
#         return
#     curses.curs_set(0)
#     stdscr.nodelay(True)
#     stdscr.refresh()
#     game_win: curses.window = curses.newwin(
#         GAME_HEIGHT, GAME_WIDTH, 0, (curses.COLS // 2) - (GAME_WIDTH // 2)
#     )
#     game_win.nodelay(True)
#     last_time = time.time()
#     while True:
#         # debug_win.erase()
#         # display_arena(debug_win, arena)
#         # debug_win.refresh()
#         current_time = time.time()
#         dt = current_time - last_time
#         last_time = current_time
#         game_win.erase()
#         game_win.box()
#         for row, row_data in enumerate(arena):
#             for col, _ in enumerate(row_data):
#                 if arena[row][col] != 0:
#                     game_win.addch(row - 1, col, "#")

#         c = game_win.getch()
#         if c == ord("q"):
#             break
#         # if c == ord("d") and not (x >= GAME_WIDTH - CURRENT_SHAPE_WIDTH - 2):
#         if c == ord("d") and not check_collision(
#             new_y, x + 1, shapes[CURRENT_SHAPE_INDEX], arena
#         ):
#             x += 1
#         if c == ord("a") and not check_collision(
#             new_y, x - 1, shapes[CURRENT_SHAPE_INDEX], arena
#         ):
#             x -= 1
#         if c == ord("s") and not check_collision(
#             new_y, x, shapes[CURRENT_SHAPE_INDEX], arena
#         ):
#             y += 1
#         new_y = y + (FALL_SPEED * dt)
#         if check_collision(new_y, x, shapes[CURRENT_SHAPE_INDEX], arena):
#             for py, px in shapes[CURRENT_SHAPE_INDEX]:
#                 arena[int(y) + py][px + int(x)] = 1
#             y, x = DEFAULT_Y, DEFAULT_X
#             CURRENT_SHAPE_INDEX = random.randint(0, len(shapes) - 1)
#             CURRENT_SHAPE_WIDTH = 0
#             CURRENT_SHAPE_HEIGHT = 0
#         else:
#             y = new_y
#         for py, px in shapes[CURRENT_SHAPE_INDEX]:
#             if py > CURRENT_SHAPE_HEIGHT:
#                 CURRENT_SHAPE_HEIGHT = py
#             if px > CURRENT_SHAPE_WIDTH:
#                 CURRENT_SHAPE_WIDTH = px
#             game_win.addch(int(new_y) + py, int(x) + px, "#")
#         game_win.refresh()
#         time.sleep(1 / FPS)


def main(stdscr: curses.window):
    if curses.LINES < GAME_HEIGHT or curses.COLS < (curses.COLS // 2 + GAME_WIDTH):
        print("Terminal window too small!")
        return
    curses.curs_set(0)
    stdscr.nodelay(True)
    stdscr.refresh()
    game = Game(stdscr)
    game.run()


curses.wrapper(main)
