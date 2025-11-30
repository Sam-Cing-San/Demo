# project structure
# main.py
# board.py
# player.py
# combat.py
# ui.py

###############################
# main.py
###############################
import ui
import board

def main():
    ui.init()
    board.generate_board()
    ui.game_loop()  # 游戏循环

if __name__ == '__main__':
    main()

