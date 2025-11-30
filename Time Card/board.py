# project structure
# main.py
# board.py
# player.py
# combat.py
# ui.py

###############################
# board.py —— 地图与移动
###############################
import random
import ui
import combat
import player

GRID_W, GRID_H = 8, 8
CELL = 64

START = (4, 7)
GOAL  = (4, 0)

MONSTER = '#'
SAFE = '.'

board = []
cleared = []
player_pos = [START[0], START[1]]
boss_pos   = [GOAL[0],  GOAL[1]]

def generate_board():
    global board, cleared
    board = []
    for y in range(GRID_H):
        row = []
        for x in range(GRID_W):
            tile = MONSTER if random.random() < 0.55 else SAFE
            row.append(tile)
        board.append(row)

    board[START[1]][START[0]] = SAFE
    board[GOAL[1]][GOAL[0]]   = MONSTER

    cleared = [[False for _ in range(GRID_W)] for _ in range(GRID_H)]

def try_move(dx, dy):
    nx = player_pos[0] + dx
    ny = player_pos[1] + dy

    if 0 <= nx < GRID_W and 0 <= ny < GRID_H:
        player_pos[0], player_pos[1] = nx, ny
        ui.draw_board()

        tile = board[ny][nx]
        if tile == MONSTER and not cleared[ny][nx]:
            m = combat.generate_monster()
            combat.start_combat(m, (nx, ny))  # 战斗结束后会自动标记 cleared
    else:
        ui.log("Cannot move.")

