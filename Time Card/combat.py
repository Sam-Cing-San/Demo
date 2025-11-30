# project structure
# main.py
# board.py
# player.py
# combat.py
# ui.py

###############################
# combat.py —— 战斗系统（Pygame 模态循环）
################################
import random, pygame
import ui, player, board

def generate_monster():
    skills = [
        {'name':'Scratch','dmg':4},
        {'name':'Bite',   'dmg':7},
        {'name':'Roar',   'dmg':3},
    ]
    random.shuffle(skills)
    skills.append({'name':'Regen','dmg':0})

    return {
        'name': random.choice(['Slime','Wolf','Goblin','Shade']),
        'hp': random.randint(18, 36),
        'skills': list(skills),
        'max_skills': list(skills),
    }

def start_combat(monster, pos):
    clock = pygame.time.Clock()
    enemy = monster
    running = True

    # 玩家回合开始
    def start_player_turn():
        player.player_ap += player.player_ap_gain
        player.player_ap = min(player.player_ap, player.player_ap_max)
        ui.log(f"-- Player Turn +{player.player_ap_gain} AP ({player.player_ap}/{player.player_ap_max}) --")

    start_player_turn()

    while running:
        for ev in pygame.event.get():
            if ev.type == pygame.QUIT:
                pygame.quit(); raise SystemExit

            # 技能按键
            if ev.type == pygame.KEYDOWN:
                if ev.key in (pygame.K_1, pygame.K_KP1):
                    if len(player.skills) >= 1:
                        use_skill(0, enemy, pos)

                if ev.key in (pygame.K_2, pygame.K_KP2):
                    if len(player.skills) >= 2:
                        use_skill(1, enemy, pos)

                if ev.key in (pygame.K_3, pygame.K_KP3):
                    if len(player.skills) >= 3:
                        use_skill(2, enemy, pos)

                if ev.key == pygame.K_e:
                    enemy_turn(enemy, pos)

            # 鼠标点击技能按钮
            if ev.type == pygame.MOUSEBUTTONDOWN:
                mx, my = ev.pos
                for i, rect in enumerate(ui.skill_buttons_rects()):
                    if rect.collidepoint(mx, my):
                        use_skill(i, enemy, pos)

        # 绘制战斗界面
        ui.draw_board(in_combat=True, enemy=enemy)
        ui.draw_combat_ui(enemy)
        pygame.display.flip()
        clock.tick(30)

        # 胜负条件
        if enemy['hp'] <= 0:
            ui.log("Enemy defeated!")
            board.cleared[pos[1]][pos[0]] = True
            ui.draw_board()
            return

        if player.player_hp <= 0:
            ui.log("You died! Game Over.")
            pygame.time.wait(1200)
            pygame.quit()
            raise SystemExit

def use_skill(idx, enemy, pos):
    sk = player.skills[idx]

    if player.player_ap < sk['cost']:
        ui.log("Not enough AP.")
        return

    player.player_ap -= sk['cost']
    enemy['hp'] -= sk['dmg']

    ui.log(f"You used {sk['name']} (-{sk['cost']} AP) → Enemy -{sk['dmg']} HP")

def enemy_turn(enemy, pos):
    if not enemy['skills']:
        enemy['skills'] = list(enemy['max_skills'])

    sk = enemy['skills'].pop(0)

    ui.log(f"Enemy uses {sk['name']} (-{sk['dmg']} HP)")
    player.player_hp -= sk['dmg']

    if sk['name'] == 'Regen':
        enemy['skills'] = list(enemy['max_skills'])
