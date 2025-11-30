# project structure
# main.py
# board.py
# player.py
# combat.py
# ui.py

###############################
# player.py —— 玩家数据
###############################
player_hp = 30
player_max_hp = 30

# AP（行动点数）
player_ap = 0
player_ap_gain = 4
player_ap_max = 10

skills = [
    {'name': 'Strike', 'dmg': 6, 'cost': 2},
    {'name': 'Guard',  'dmg': 0, 'cost': 1},
    {'name': 'Big Hit','dmg': 12,'cost': 4},
]

