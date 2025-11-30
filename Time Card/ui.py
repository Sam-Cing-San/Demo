# project structure
# main.py
# board.py
# player.py
# combat.py
# ui.py

###############################
# ui.py —— 绘图、UI、输入系统（纯 Pygame）
###############################
import pygame, sys
import board, player, combat

pygame.init()

WIDTH  = board.GRID_W * board.CELL + 320
HEIGHT = board.GRID_H * board.CELL

SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Time Card (Pygame Demo)")

FONT = pygame.font.SysFont(None, 20)
BIG  = pygame.font.SysFont(None, 28)

# 颜色
BG   = (200,200,200)
WHITE= (240,240,240)
BLACK= (40,40,40)
GRAY = (160,160,160)
GREEN= (50,180,50)
RED  = (200,40,40)
BLUE = (60,140,200)

# 技能按钮位置
SKILL_BTN_X = board.GRID_W * board.CELL + 20
SKILL_BTN_Y = 40
SKILL_BTN_W = 260
SKILL_BTN_H = 40
SKILL_GAP   = 8

def init():
    pass

# 简易日志
logs = []
def log(t):
    print(t)
    logs.append(t)
    if len(logs) > 100:
        logs.pop(0)

def draw_board(in_combat=False, enemy=None):
    SCREEN.fill(BG)

    # 地图绘制
    for y in range(board.GRID_H):
        for x in range(board.GRID_W):
            tile = board.board[y][x]

            if board.cleared[y][x]:
                color = GRAY
            elif tile == board.MONSTER:
                color = BLACK
            else:
                color = WHITE

            rect = pygame.Rect(x*board.CELL, y*board.CELL, board.CELL, board.CELL)
            pygame.draw.rect(SCREEN, color, rect)
            pygame.draw.rect(SCREEN, (0,0,0), rect, 1)

            # 玩家
            if (x,y) == tuple(board.player_pos):
                SCREEN.blit(BIG.render("P", True, GREEN),
                            (x*board.CELL+20, y*board.CELL+18))

            # Boss
            if (x,y) == tuple(board.boss_pos):
                SCREEN.blit(BIG.render("B", True, RED),
                            (x*board.CELL+20, y*board.CELL+18))

    # 右侧面板
    panel = pygame.Rect(board.GRID_W * board.CELL, 0, 320, HEIGHT)
    pygame.draw.rect(SCREEN, (220,220,220), panel)

    # 日志显示
    y = 10
    for line in logs[-15:]:
        SCREEN.blit(FONT.render(line, True, (10,10,10)),
                    (board.GRID_W * board.CELL + 10, y))
        y += 18

    # 状态栏
    SCREEN.blit(FONT.render(f"HP: {player.player_hp}/{player.player_max_hp}", True, BLACK),
                (board.GRID_W * board.CELL + 10, HEIGHT - 60))
    SCREEN.blit(FONT.render(f"AP: {player.player_ap}/{player.player_ap_max}", True, BLACK),
                (board.GRID_W * board.CELL + 10, HEIGHT - 40))

    if in_combat and enemy is not None:
        draw_combat_panel(enemy)

def draw_combat_panel(enemy):
    # 敌人信息
    SCREEN.blit(BIG.render(enemy['name'], True, BLACK),
                (SKILL_BTN_X, 4))
    SCREEN.blit(FONT.render(f"Enemy HP: {enemy['hp']}", True, BLACK),
                (SKILL_BTN_X, 32))

    # 技能按钮
    for i, sk in enumerate(player.skills):
        bx = SKILL_BTN_X
        by = SKILL_BTN_Y + i*(SKILL_BTN_H + SKILL_GAP)

        rect = pygame.Rect(bx, by, SKILL_BTN_W, SKILL_BTN_H)
        pygame.draw.rect(SCREEN, BLUE, rect)
        pygame.draw.rect(SCREEN, BLACK, rect, 2)

        SCREEN.blit(FONT.render(f"{i+1}. {sk['name']} (Cost {sk['cost']})",
                                True, WHITE),
                    (bx+8, by+12))

    # 提示
    SCREEN.blit(
        FONT.render("Press 1-3 to use skills | E = End Turn", True, BLACK),
        (SKILL_BTN_X, SKILL_BTN_Y + 3*(SKILL_BTN_H+SKILL_GAP)+8)
    )

def draw_combat_ui(enemy):
    draw_combat_panel(enemy)

def skill_buttons_rects():
    rects = []
    for i in range(len(player.skills)):
        rects.append(
            pygame.Rect(
                SKILL_BTN_X,
                SKILL_BTN_Y + i*(SKILL_BTN_H + SKILL_GAP),
                SKILL_BTN_W,
                SKILL_BTN_H
            )
        )
    return rects

def game_loop():
    clock = pygame.time.Clock()
    running = True

    while running:
        for ev in pygame.event.get():
            if ev.type == pygame.QUIT:
                running = False

            if ev.type == pygame.KEYDOWN:
                if ev.key in (pygame.K_UP, pygame.K_w):
                    board.try_move(0, -1)
                if ev.key in (pygame.K_DOWN, pygame.K_s):
                    board.try_move(0, 1)
                if ev.key in (pygame.K_LEFT, pygame.K_a):
                    board.try_move(-1, 0)
                if ev.key in (pygame.K_RIGHT, pygame.K_d):
                    board.try_move(1, 0)

        draw_board()
        pygame.display.flip()
        clock.tick(30)

    pygame.quit()
    sys.exit()
