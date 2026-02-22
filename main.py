import pygame
import sys
import os
import time

pygame.init()

clock = pygame.time.Clock()
DESIGN_W = 720
DESIGN_H = 1600
flags = pygame.SCALED
win = pygame.display.set_mode(
    (DESIGN_W, DESIGN_H),
    pygame.FULLSCREEN, flags)

width, height = DESIGN_W, DESIGN_H

pygame.init()
logo_img = pygame.image.load("asset/picture/as_logo.png").convert()
logo_img = pygame.transform.smoothscale(logo_img, (250, 250))
logo_rect = logo_img.get_rect(center=(DESIGN_W//2, DESIGN_H//2))
def loading_screen():
    win.fill((10, 40, 10))
    win.blit(logo_img, logo_rect)    
    pygame.display.flip()
    pygame.event.pump() 
    
loading_screen()
loading_duration = 5000
loading_start_time = pygame.time.get_ticks()

# ----- LOADING BAR SETTINGS -----
bar_width = 500
bar_height = 25
bar_x = width // 2 - bar_width // 2
bar_y = height - 120
font = pygame.font.SysFont(None, 60)
def draw_loading_screen(progress):
    win.fill((20,120,20))

    win.blit(logo_img, logo_rect)

    # bar background
    pygame.draw.rect(win, (40,40,40),
                     (bar_x, bar_y, bar_width, bar_height))

    # bar fill
    fill_width = int(progress * bar_width)

    pygame.draw.rect(win, (0,255,120),
                     (bar_x, bar_y, fill_width, bar_height))

    # percentage text
    percent = int(progress * 100)
    text = font.render(f"{percent}%", True, (255,255,255))
    win.blit(text, (width//2 - 30, bar_y - 45))
    text1 = font.render("Just loading...", True, (255,255,255))
    win.blit(text1, (width//2 - 80, bar_y - 120))
    pygame.display.update()

loading = True

while loading:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # how much time passed
    elapsed = pygame.time.get_ticks() - loading_start_time

    # progress between 0 and 1
    progress = min(elapsed / loading_duration, 1)

    draw_loading_screen(progress)
    if progress >= 1:
        loading = False

    clock.tick(60)
      
import random
import math
from config import *
from saves import *
from modules import *

BASE_DIR = os.path.dirname(os.path.abspath(sys.argv[0]))
os.chdir(BASE_DIR)

pygame.mixer.init()

from assets import *

PAUSE_BTN = pygame.Rect(width // 2, 20, 40, 40)

pygame.mixer.set_num_channels(16)
pygame.mixer.music.set_volume(0.2)   

boss_intro.set_volume(0.4)
laser_sound.set_volume(0.1)
level1_voice.set_volume(1.0)
level2_voice.set_volume(1.0)
level3_voice.set_volume(1.0)
level4_voice.set_volume(1.0)
level5_voice.set_volume(1.0)
level7_voice.set_volume(1.0)
level8_voice.set_volume(1.0)
level9_voice.set_volume(1.0)
count3.set_volume(1.0)
power1_sound.set_volume(0.1)
power2_sound.set_volume(0.1)
pygame.mixer.music.play(-1)

bg_img = pygame.transform.scale(bg_img, (width, height))
green_bg_img = pygame.transform.scale(green_bg_img, (width, height))
bg_dark_img = pygame.transform.scale(bg_dark_img, (width, height))
shop_bg = pygame.transform.scale(shop_bg, (width, height))
       
player_x = width // 2 - player_w // 2
player_y = height - 400
slow_end_time = 0
player_s = BASE_PLAYER_SPEED
player_target_x = player_x
SMOOTH_SPEED = 0.25 
PLAYER_HP_BAR_Y = height - 170
MAX_PLAYER_LIVES = player_hp
game_surface = pygame.Surface((width, height))

particles = []
ball_x = random.randint(ball_r , width - ball_r)
player_trail = []
e_x = random.randint(e_r , width - e_r)
e_y = -e_r * 1.2
e2_x = random.randint(e2_r, width - e2_r)
e2_y = -e2_r * 2
enemy2_active = False
e3_x = random.randint(e3_r, width - e3_r)
e3_y = -e3_r * 2
enemy3_active = False
ball_y = -ball_r 
b_x, b_y = 0, height - 370
boss_x = width/2 -100
boss_y = -300
play_y = height // 3
boss_shield_flash = False
boss_shield_flash_start = 0
boss_shield_cycle_start = pygame.time.get_ticks()
POWER1_SOUND_STOP = pygame.USEREVENT + 1
power1_sound_playing = False
shield_energy = SHIELD_MAX
last_shield_update = pygame.time.get_ticks()

# Bonus ball
bonus_x = random.randint(bonus_r,width-bonus_r)
bonus_y = -bonus_r * 1.5
bonus_active = False
bonus_spawned = False
bg_y1 = 0
bg_y2 = -height
bg_x = 0
bg_width = bg_dark_img.get_width()

#Safe zone
SAFE_ZONE_H = height
safe_zone_x = random.randint(0, width - SAFE_ZONE_W)
safe_zone_y = player_y + player_h // 2 - SAFE_ZONE_H // 2
safe_zone_spawn_time = 0
safe_zone_cooldown = pygame.time.get_ticks()
safe_zone = False


# POWER UP
power_x = random.randint(power_r, width - power_r)
power_y = -10000
power_duration = 0
power2_duration = 0
active_powers = []
bullets = []
boss_enemy_rects = []
boss_enemy_dirs = []  
power_active = False
power_end_time = 0
p_x = random.randint(p_r, width - p_r)
p_y = -1000
p_a = False
power_remaining = 0
p_remaining = 0
current_stage = 0
game_state = "menu"
gameover_sound_played = False
coins_saved = False
boss_defeated = False
boss_x = width/2 - 150
boss_y = -310
boss_zigzag_dir = 1
bullet_active = False
button_active = False
boss_state = None
power1_on_screen = False
power2_on_screen = False
intro_start_time = 0
green_enemies = []
intro_phase = "title"

data = load_data()
coins = data["coins"]
highscore = data["highscore"]
power1 = data["invincible"]
double = data["double"]
        
score = 0
lives = 3
ammo = 0
stars_earned = 0
boss_fight_start_time = 0
boss_timer_started = False
time_text = "00:00"
menu_font = pygame.font.SysFont(None, 100)
small_font = pygame.font.SysFont(None, 30)
catching_font = pygame.font.SysFont(None, 120)
font_small = pygame.font.SysFont("arial", 48, bold=True)
run = True
drag = False
shoot_pressed = False
paused = False
level_finished = False
current_level_name = None
current_level_num = None
music_playing = False
light_skin = False
power_ready_time = 0
power2_ready_time = 0
played_level_name = False
boss_active = False
boss_state = "idle"  
boss_spawn_time = 0
boss_attack = 1
shake_time = 0
boss_waiting_next_wave = False
boss_wave_clear_time = 0
boss_laser = None
laser_active = False
laser_falling = False
boss_shield = False
laser_start_time = 0
laser_cooldown_time = 0
LASER_WIDTH = 80
LASER_SPEED = 60
btn_effect_active = False
btn_effect_start = 0
btn_effect_action = None
btn_effect_rect = None
btn_effect_img = None
#surprise
surprise_active = False
current_surprise = None
surprise_start_time = 0
last_surprise_time = 0
DRONE_ACTIVATE_Y = int(height * 0.7)
boss_drones = [] 
seeds = [] 
MISSILE_ACCEL_Y = int(height * 0.45)
boss_missiles = []
last_missile_time = 0
boss_mine_drones = []
hit_player = False
# Second laser
boss_laser2 = None
laser2_active = False
laser2_falling = False
laser2_start_time = 0
boss_hp = BOSS_MAX_HP
boss_attack_side = "left"
boss_using_enemy = False
played_counts = {3: False, 2: False, 1: False}
played_go = False
damage_popups = []
blasts = []
level_voice = {
    1: level1_voice,
    2: level2_voice,
    3: level3_voice,
    4: level4_voice,
    5: level5_voice,
    6: level6_voice,
    7: level7_voice,
    8: level8_voice,
    9: level9_voice
}

count_sounds = {
    3: count3,
    2: count2,
    1: count1
}

go_sound = go_sound
volcano_bursts = []
burst_respawn_time = 0
burst_enemy = {
    "x": random.randint(40, width - 40),
    "y": -120,
    "fall_speed": 4,
    "active": False
}
selected_level = None
level_click_time = 0
arrow_x = width//2 + 80
arrow_y = height-400
worm_time = 0
                    
# Restart game
def reset_game(new_state):
    global player_x
    global game_state
    global score, lives, stars_earned
    global ball_x, ball_y, ball_s
    global bonus_active, bonus_spawned, bonus_x, bonus_y, bonus_s
    global current_level_name, current_level_num
    global intro_phase, intro_start_time
    global boss_spawn_time
    global played_level_name
    global enemy2_active, enemy3_active
    global e_x, e_y, e_s, e_x_speed
    global e2_x, e2_y, e2_speed, e2_x_speed
    global e3_x, e3_y, e3_speed, e3_x_speed
    global particles
    global power_active, power_end_time, power_remaining
    global power2_duration, power_duration
    global p_a, p_x, p_y, p_s, p_remaining
    global power_x, power_y, power_speed
    global bullets
    global boss_enemy_rects, boss_enemy_dirs
    global boss_active, boss_state, boss_hp
    global boss_x, boss_y, music_playing 
    global boss_attack, boss_attack_done
    global boss_using_enemy, boss_waiting_next_wave
    global boss_wave_clear_time
    global boss_laser, laser_active, laser_falling, boss_defeated
    global laser_start_time, laser_cooldown_time
    global shake_time, ammo
    global bullet_active, button_active
    global power1_on_screen, power2_on_screen
    global played_counts, played_go
    global paused, gameover_sound_played
    global btn_effect_active, btn_effect_start, btn_effect_action, btn_effect_rect, btn_effect_img
    global boss_laser, laser_falling, laser_active, boss2_laser, laser2_falling, laser2_active
    global player_hp, current_stage
    global volcano_bursts, burst_enemy, burst_respawn_time
    global green_enemies, seeds
    global level_finished
   
    # ---------- BUTTON EFFECT ----------
    btn_effect_active = False
    btn_effect_start = 0
    btn_effect_action = None
    btn_effect_rect = None
    btn_effect_img = None
    # ---------- SCORE / PLAYER ----------
    score = 0
    lives = 3
    ammo = 0
    stars_earned = 0
    paused = False
    player_x = width // 2 - player_w // 2
    player_hp = 20
    # ---------- BALL ----------
    ball_s = 12
    ball_y = -ball_r
    ball_x = random.randint(ball_r, width - ball_r)

    # ---------- ENEMIES ----------
    e_y = -e_r * 1.5
    e_x = random.randint(e_r, width - e_r)
    e_s = 5
    e_x_speed = 2

    enemy2_active = False
    e2_y = -e2_r * 1.5
    e2_x = random.randint(e2_r, width - e2_r)
    e2_speed = 5
    e2_x_speed = 5

    enemy3_active = False
    e3_y = -e3_r * 1.5
    e3_x = random.randint(e3_r, width - e3_r)
    e3_speed = 5
    e3_x_speed = 5
    boss_laser2 = None
    laser2_active = False
    laser2_falling = False
    laser_active = False
    laser_falling = False
    boss_laser = None
    reset_shadow_enemy(
    shadow_enemy)
    
    # ---------- VOLCANO BURST ----------
    volcano_bursts.clear()
    burst_enemy["active"] = False
    burst_enemy["x"] = random.randint(40, width - 40)
    burst_enemy["y"] = -120
    burst_enemy["fall_speed"] = 4
    burst_respawn_time = pygame.time.get_ticks()
    
    # ---------- GREEN ENEMIES ----------
    for enemy in green_enemies:
        enemy["x"] = random.randint(40, width - 40)
        enemy["y"] = random.randint(-800, -100)
        enemy["speed"] = random.randint(3, 6)
    seeds.clear()

    # ---------- BONUS ----------
    bonus_active = False
    bonus_spawned = False
    bonus_y = -bonus_r * 1.5
    bonus_x = random.randint(bonus_r, width - bonus_r)
    bonus_s = 4

    # ---------- POWER UPS ----------
    power_active = False
    power_duration = 0
    power2_duration = 0
    power_remaining = 0
    power_end_time = 0

    p_a = False
    p_remaining = 0
    p_y = -3000
    p_x = random.randint(p_r, width - p_r)
    p_s = 4

    power_y = -5000
    power_x = random.randint(power_r, width - power_r)
    power_speed = 4

    power1_on_screen = False
    power2_on_screen = False

    # ---------- BOSS ----------
    boss_active = False
    boss_defeated = False
    boss_state = "idle"
    boss_hp = BOSS_MAX_HP
    boss_x = width / 2 - 150
    boss_y = -310
    boss_attack = 1
    boss_attack_done = False
    boss_using_enemy = False
    boss_waiting_next_wave = False
    boss_wave_clear_time = 0

    # ---------- BOSS ATTACKS --#--------
    boss_laser = None
    laser_active = False
    laser_falling = False
    laser_start_time = 0
    laser_cooldown_time = 0

    boss_enemy_rects.clear()
    boss_enemy_dirs.clear()

    # ---------- EFFECTS ----------
    bullets.clear()
    particles.clear()
    shake_time = 0

    # ---------- UI / INPUT ----------
    bullet_active = False
    button_active = False
    current_level_name = None
    current_level_num = None
    boss_spawn_time = 0
    boss_defeated = False
    played_level_name = False
    intro_phase = "title"
    intro_start_time = 0
    current_stage = 0
    level_finished = False
    
    # ---------- COUNTDOWN ----------
    played_counts = {3: False, 2: False, 1: False}
    played_go = False
    game_state = new_state
    pygame.mixer.music.stop()
    music_playing = False
    gameover_sound_played = False
    boss_intro.stop()
    ensure_music()
    
def safe_quit():
    data = load_data()
    data["coins"] = coins
    data["highscore"] = highscore
    data["invincible"] = power1
    data["double"] = double
    save_data(data)
    pygame.quit()
    sys.exit()
                
play_rect = pygame.Rect(play_x+110, play_y-100,play_w-240,play_h-60)
continue_rect = pygame.Rect(play_x+120,play_y+110,play_w-240,play_h-60)
restart_rect = pygame.Rect(play_x+120,play_y+200,play_w-240,play_h-60)
restart1_rect = pygame.Rect(play_x+120,play_y+300,play_w-240,play_h-60)
leave_rect = pygame.Rect(play_x+120,play_y+20,play_w-240,play_h-60)
h_rect = pygame.Rect(play_x+110,play_y+100,play_w-240,play_h-60)
quit_rect = pygame.Rect(1,5,50,50)
cut_rect = pygame.Rect(30,height-200,100,100)
over_rect = pygame.Rect(play_x+120,play_y+200,play_w-240,play_h-60)
shop_rect = pygame.Rect(play_x+110, play_y+200, play_w-240, play_h-60)
Power_buy_rect = pygame.Rect(330,370,340,80)
skin_buy_rect = pygame.Rect(width+ 370, 900,340,80)
equip_rect = pygame.Rect(width+ 30, 490,220,60)
unequip_rect = pygame.Rect(width*2 - 230, 490,220,60)
power1_use = pygame.Rect(20,height-200,140,140)
Power2_buy_rect = pygame.Rect(330,860,340,80)
power2_use = pygame.Rect(width-160,height-180,100,100)
menu_rect = pygame.Rect(play_x + 120,play_y+290,play_w-240,play_h-60)
menu2_rect = pygame.Rect(play_x + 120,play_y+400,play_w-240,play_h-60)
level_rect = pygame.Rect(play_x+110, play_y, play_w-240, play_h-60)
level1_rect = pygame.Rect(50,130,250,250)
level2_rect = pygame.Rect(450,130,250,250)
level3_rect = pygame.Rect(50,420,250,250)
level4_rect = pygame.Rect(450,420,250,250)
level5_rect = pygame.Rect (50,710,250,250)
level6_rect = pygame.Rect(450,710,250,250)
level7_rect = pygame.Rect(50,130,250,250)
level8_rect = pygame.Rect(450,130,250,250)
level9_rect = pygame.Rect(50,420,250,250)
level_pause = pygame.Rect(width/2-55, 3, 50,50)
pause_menu = pygame.Rect(play_x + 120,play_y+390,play_w-240,play_h-60)
pause_continue = pygame.Rect(play_x + 120,play_y+210,play_w-240,play_h-60)
pause1_continue = pygame.Rect(play_x + 120,play_y+210,play_w-240,play_h-60)
pause_restart = pygame.Rect(play_x + 120,play_y+300,play_w-240,play_h-60)
attack_rect = pygame.Rect(player_x + player_w // 2 - 4,player_y,30,35)
retry_rect = pygame.Rect(play_x + 120,play_y+280,play_w-240,play_h-60)
next_rect = pygame.Rect(play_x + 120,play_y+280,play_w-240,play_h-60)
e_rect = pygame.Rect(e_x - e_r,e_y - e_r, e_r * 2, e_r * 2)
next_stage = pygame.Rect(width//2 + 80,height-400,250,200)
previous_stage = pygame.Rect(80,height-400,250,200)
safe_zone_surface = pygame.Surface(
    (SAFE_ZONE_W, SAFE_ZONE_H),
    pygame.SRCALPHA)
safe_zone_surface.fill((0, 255, 255, SAFE_ZONE_ALPHA))

def draw_text(text, size, x, y, color):
    font = pygame.font.Font(None, size)
    txt = font.render(text, True, color)

    win.blit(txt, (x + y))         
                      
levels = {
    1: {
        "rect": level1_rect,
        "phase": "phase 1",
        "clicked_img": clicked_level_imgs[0]
    },
    2: {
        "rect": level2_rect,
        "phase": "phase 1",
        "clicked_img": clicked_level_imgs[1] 
    },
    3: {
        "rect": level3_rect,
        "phase": "phase 1",
        "clicked_img": clicked_level_imgs[2]
    },
    4: {
        "rect": level4_rect,
        "phase": "phase 1",
        "clicked_img": clicked_level_imgs[3]
    },
    5: {
        "rect": level5_rect,
        "phase": "phase 1",
        "clicked_img": clicked_level_imgs[4]
    },
    6: {
        "rect": level6_rect,
        "phase": "phase 1",
        "clicked_img": clicked_level_imgs[5]
    },
    7: {
        "rect": level7_rect,
        "phase": "phase 2",
        "clicked_img": clicked_level_imgs[6]
    },
    8: {
        "rect": level8_rect,
        "phase": "phase 2",
        "clicked_img": clicked_level_imgs[7]
    },
    9: {
        "rect": level9_rect,
        "phase": "phase 2",
        "clicked_img": clicked_level_imgs[7] 
    }
}

shadow_enemy = {
    "x": width // 2,
    "y": -120,
    "state": "single", 
    "clones": []
}
real_index = random.choice([0, 1, 2])

def reset_level(level_num):

    global score, lives, stars_earned
    global player_x, player_hp
    global ball_x, ball_y, ball_s

    global enemy2_active, enemy3_active
    global e_x, e_y, e_s, e_x_speed
    global e2_x, e2_y, e2_speed, e2_x_speed
    global e3_x, e3_y, e3_speed, e3_x_speed

    global bonus_active, bonus_spawned, bonus_x, bonus_y, bonus_s

    global power_active, power_duration, power2_duration
    global power_remaining, power_end_time
    global p_a, p_x, p_y, p_s, p_remaining
    global power_x, power_y, power_speed
    global power1_on_screen, power2_on_screen

    global bullets, particles, shake_time
    global ammo

    global boss_active, boss_defeated, boss_state, boss_hp
    global boss_x, boss_y
    global boss_attack, boss_attack_done
    global boss_using_enemy, boss_waiting_next_wave
    global boss_wave_clear_time

    global boss_laser, laser_active, laser_falling
    global laser_start_time, laser_cooldown_time

    global boss_enemy_rects, boss_enemy_dirs

    global volcano_bursts, burst_enemy, burst_respawn_time
    global green_enemies, seeds

    global paused, music_playing
    global level_finished

    # ---------- PLAYER ----------
    score = 0
    lives = 3
    stars_earned = 0
    paused = False
    ammo = 0
    player_hp = 20
    player_x = width // 2 - player_w // 2

    # ---------- BALL ----------
    ball_s = 12
    ball_y = -ball_r
    ball_x = random.randint(ball_r, width - ball_r)

    # ---------- ENEMY 1 ----------
    e_y = -e_r * 1.5
    e_x = random.randint(e_r, width - e_r)
    e_s = 5
    e_x_speed = 2

    # ---------- ENEMY 2 ----------
    enemy2_active = False
    e2_y = -e2_r * 1.5
    e2_x = random.randint(e2_r, width - e2_r)
    e2_speed = 5
    e2_x_speed = 5

    # ---------- ENEMY 3 ----------
    enemy3_active = False
    e3_y = -e3_r * 1.5
    e3_x = random.randint(e3_r, width - e3_r)
    e3_speed = 5
    e3_x_speed = 5

    # ---------- SHADOW ENEMY ----------
    reset_shadow_enemy(shadow_enemy)

    # ---------- VOLCANO ----------
    volcano_bursts.clear()
    burst_enemy["active"] = False
    burst_enemy["x"] = random.randint(40, width - 40)
    burst_enemy["y"] = -120
    burst_enemy["fall_speed"] = 4
    burst_respawn_time = pygame.time.get_ticks()

    # ---------- GREEN ENEMIES ----------
    for enemy in green_enemies:
        enemy["x"] = random.randint(40, width - 40)
        enemy["y"] = random.randint(-800, -100)
        enemy["speed"] = random.randint(3, 6)
    seeds.clear()

    # ---------- BONUS ----------
    bonus_active = False
    bonus_spawned = False
    bonus_y = -bonus_r * 1.5
    bonus_x = random.randint(bonus_r, width - bonus_r)
    bonus_s = 4

    # ---------- POWERS ----------
    power_active = False
    power_duration = 0
    power2_duration = 0
    power_remaining = 0
    power_end_time = 0

    p_a = False
    p_remaining = 0
    p_y = -3000
    p_x = random.randint(p_r, width - p_r)
    p_s = 4

    power_y = -5000
    power_x = random.randint(power_r, width - power_r)
    power_speed = 4

    power1_on_screen = False
    power2_on_screen = False

    # ---------- BOSS ----------
    boss_active = False
    boss_defeated = False
    boss_state = "idle"
    boss_hp = BOSS_MAX_HP
    boss_x = width / 2 - 150
    boss_y = -310
    boss_attack = 1
    boss_attack_done = False
    boss_using_enemy = False
    boss_waiting_next_wave = False
    boss_wave_clear_time = 0

    # ---------- LASERS ----------
    boss_laser = None
    laser_active = False
    laser_falling = False
    laser_start_time = 0
    laser_cooldown_time = 0

    boss_enemy_rects.clear()
    boss_enemy_dirs.clear()

    # ---------- EFFECTS ----------
    bullets.clear()
    particles.clear()
    shake_time = 0

    # ---------- STATE ----------
    level_finished = False

    pygame.mixer.music.stop()
    music_playing = False
    ensure_music()
    
def spawn_boss_enemies(boss_x, boss_y, boss_w):
    rects = []
    
    BALL_COUNT = 6
    ENEMY_SIZE = e_r * 2
    GAP = 60

    total_width = BALL_COUNT * ENEMY_SIZE + (BALL_COUNT - 1) * GAP
    start_x = boss_x + (boss_w - total_width) // 2
    
    for i in range(BALL_COUNT):
        x = start_x + i * (ENEMY_SIZE + GAP)
        y = -ENEMY_SIZE   

        rect = pygame.Rect(x, y, ENEMY_SIZE, ENEMY_SIZE)
        rects.append(rect)

    return rects

def spawn_boss_laser():
    global boss_laser, laser_active, laser_falling, laser_start_time, laser_cooldown_time, shake_time

    while True:
        x = random.randint(0, design_width - LASER_WIDTH)
        test_rect = pygame.Rect(x, 0, LASER_WIDTH, height)

        if not test_rect.colliderect(safe_zone_rect):
            break
            
    boss_laser = pygame.Rect(x, 0, LASER_WIDTH, 1)

    laser_active = True
    laser_falling = True
    laser_start_time = pygame.time.get_ticks()

def spawn_boss_laser2():
    global boss_laser2, laser2_active, laser2_falling, laser2_start_time

    x = random.randint(0, design_width - LASER_WIDTH)

    if safe_zone and safe_zone_x <= x <= safe_zone_x + SAFE_ZONE_W:
        x = safe_zone_x + SAFE_ZONE_W + 40
        x = min(x, width - LASER_WIDTH)

    boss_laser2 = pygame.Rect(x, 0, LASER_WIDTH, 1)
    laser2_active = True
    laser2_falling = True
    laser2_start_time = pygame.time.get_ticks()
    
def draw_safe_zone(surface):
    if not safe_zone:
        return

    surface.blit(safe_zone_surface, safe_zone_rect.topleft)

    pygame.draw.rect(surface,(0, 255, 255),safe_zone_rect,2)

def update_boss_shield():
    global boss_shield
    boss_shield = laser_active or len(boss_enemy_rects) > 0

def update_shield_energy(boss_shield):
    global shield_energy, last_shield_update

    now = pygame.time.get_ticks()
    dt = now - last_shield_update
    last_shield_update = now

    if boss_shield:
        drain_per_ms = SHIELD_MAX / SHIELD_DRAIN_TIME
        shield_energy -= drain_per_ms * dt
    else:
        load_per_ms = SHIELD_MAX / SHIELD_LOAD_TIME
        shield_energy += load_per_ms * dt

    shield_energy = max(0, min(SHIELD_MAX, shield_energy))
    
def draw_boss_bars(screen):
    if boss_state != "attack":
        return

    bar_w = 400
    hp_h = 18
    reactor_h = 8

    x = width // 2 - bar_w // 2
    y = 50
    
    pygame.draw.rect(screen, (40,40,40), (x-2, y-2, bar_w+4, hp_h+4))

    hp_ratio = boss_hp / 90
    pygame.draw.rect(screen, (0,255,0), (x, y, int(bar_w * hp_ratio), hp_h))
                     
    ry = y + hp_h + 8

    pygame.draw.rect(screen, (40,40,40), (x-2, ry-2, bar_w+4, reactor_h+4))

    energy_ratio = shield_energy / SHIELD_MAX
    pygame.draw.rect(screen, (220,50,50), (x, ry, int(bar_w * energy_ratio), reactor_h))
          
def spawn_blast(x, y, radius, damage):
    blasts.append({
        "x": x,
        "y": y,
        "radius": 10,
        "max_radius": radius,
        "spawn_time": pygame.time.get_ticks(),
        "damage": damage,
        "hit": False
    })
    
def spawn_drone():
    x = random.randint(40, width - 40)
    rect = pygame.Rect(x, -DRONE_H, DRONE_W, DRONE_H)
    boss_drones.append({
        "rect": rect,
        "spawn": pygame.time.get_ticks()
    })

def update_drones(player_rect):
    now = pygame.time.get_ticks()

    for drone in boss_drones[:]:
        rect = drone["rect"]

        rect.y += DRONE_FALL_SPEED
        if safe_zone and rect.colliderect(safe_zone_rect):
            if rect.centerx < safe_zone_rect.centerx:
                rect.right = safe_zone_rect.left
                rect.x -= 20
            else:
                rect.left = safe_zone_rect.right
                rect.x += 20
                
        if rect.y >= DRONE_ACTIVATE_Y:
            if player_rect.centerx > rect.centerx:
                rect.x += DRONE_CHASE_SPEED
            else:
                rect.x -= DRONE_CHASE_SPEED

            if "active_time" not in drone:
                drone["active_time"] = now

            if now - drone["active_time"] > DRONE_LIFE_TIME:
                boss_drones.remove(drone)
                continue

        if rect.colliderect(player_rect):
            boss_drones.remove(drone)
            return True  
            
        if rect.colliderect(border_rect):
            boss_drones.remove(drone)
            continue  

    return False

def spawn_missile():
    channel = pygame.mixer.find_channel(True)
    channel.play(missile_sound)
    x = random.randint(40, width - 40)
    rect = pygame.Rect(x, -MISSILE_H, MISSILE_W, MISSILE_H)
    boss_missiles.append({
        "rect": rect,
        "dir": random.choice([-1, 1])
    })
    
def update_missiles(player_rect):
    hit_player = False

    for missile in boss_missiles[:]:
        rect = missile["rect"]

        # vertical movement
        if rect.y < MISSILE_ACCEL_Y:
            rect.y += MISSILE_START_SPEED
        else:
            rect.y += MISSILE_FAST_SPEED

        # horizontal homing (ALWAYS)
        if not (safe_zone and rect.colliderect(safe_zone_rect)):
            if player_rect.centerx > rect.centerx + 4:
                rect.x += MISSILE_X_DRIFT
            elif player_rect.centerx < rect.centerx - 4:
                rect.x -= MISSILE_X_DRIFT
        
        # safe zone reflection
        if safe_zone and rect.colliderect(safe_zone_rect):
            missile["dir"] *= -1
            if missile["dir"] > 0:
                rect.left = safe_zone_rect.right + 5
            else:
                rect.right = safe_zone_rect.left - 5
            rect.x += missile["dir"] * MISSILE_X_DRIFT

        # hit ground
        if rect.top > b_y + 100 - MISSILE_H:
            boss_missiles.remove(missile)
            blast_sound.play()
            continue

        # hit player 
        if rect.colliderect(player_rect) and not hit_player:
            blast_sound.play()
            boss_missiles.remove(missile)
            hit_player = True

    return hit_player

def spawn_mine_drone():
    x = random.randint(40, width - 40)
    rect = pygame.Rect(x, -MINE_DRONE_H, MINE_DRONE_W, MINE_DRONE_H)

    boss_mine_drones.append({
        "rect": rect,
        "state": "falling",
        "plant_time": None,
        "explode_time": None
    })
    
def update_mine_drones(player_rect):
    now = pygame.time.get_ticks()

    for mine in boss_mine_drones[:]:
        rect = mine["rect"]

        # falling
        if mine["state"] == "falling":
            rect.y += MINE_FALL_SPEED

            if rect.colliderect(border_rect):
                rect.bottom = border_rect.top
                mine["state"] = "planted"
                mine["plant_time"] = now
            
            if rect.colliderect(player_rect):
                rect.bottom = player_rect.top
                mine["state"] = "planted"
                mine["plant_time"] = now

        # planted → waiting to explode
        elif mine["state"] == "planted":
            if now - mine["plant_time"] >= MINE_EXPLODE_DELAY:

                dx = rect.centerx - player_rect.centerx
                dy = rect.centery - player_rect.centery
                distance = (dx*dx + dy*dy) ** 0.5

                boss_mine_drones.remove(mine)
                blast_sound.play()

                if distance <= MINE_RADIUS:
                    return True 

    return False

def draw_mine_drones(win):
    now = pygame.time.get_ticks()

    for mine in boss_mine_drones:
        rect = mine["rect"]

        # draw mine body
        win.blit(drone_img, rect)

        if mine["state"] == "planted":
            if now - mine["plant_time"] > 1500:
                if (now // 200) % 2 == 0:
                    pygame.draw.circle(win, (255, 80, 80), rect.center, MINE_RADIUS, 2)
                
                if mine["state"] == "exploding":
                    pygame.draw.circle(win, (255, 150, 0), rect.center, MINE_RADIUS)
                    spawn_blast(rect.centerx, rect.centery, 80, 15)
                    
def try_surprise_attack():
    global surprise_active, current_surprise, surprise_start_time, last_surprise_time

    now = pygame.time.get_ticks()

    if surprise_active:
        return

    if now - last_surprise_time >= SURPRISE_COOLDOWN:
        current_surprise = random.choice(SURPRISE_ATTACKS)
        surprise_active = True
        surprise_start_time = now
        
def reset_surprise_flags():
    if hasattr(update_surprise, "spawned"):
        del update_surprise.spawned
                        
def update_surprise():
    global surprise_active, last_surprise_time

    if not surprise_active:
        return

    now = pygame.time.get_ticks()

    # spawn only once
    if not hasattr(update_surprise, "spawned"):

        if current_surprise == "blink_strike":
            spawn_missile()

        elif current_surprise == "drone_swarm":
            spawn_drone()
        
        elif current_surprise == "border_mine":
            spawn_mine_drone()

        update_surprise.spawned = True

    # end surprise
    if now - surprise_start_time >= SURPRISE_DURATION:
        surprise_active = False
        last_surprise_time = now
        reset_surprise_flags()

def drop_seed(enemy, now):
    if now - enemy["last_shot"] >= enemy["cooldown"]:
        enemy["last_shot"] = now
        return {
            "x": enemy["x"] + 27,
            "y": enemy["y"] + 55,
            "speed": 15
        }
    return None
    
def move_green_ball(enemy):
    # horizontal zig-zag
    enemy["x"] += enemy["speed"]
    if enemy["x"] <= 0 or enemy["x"] >= width - 55:
        enemy["speed"] *= -1
    enemy["y"] += enemy["fall_speed"]
    
def update_seed(seed):
    global lives

    seed["y"] += seed["speed"]

    seed_rect = pygame.Rect(seed["x"], seed["y"], 18, 18)

    # hit ground
    if seed_rect.colliderect(border_rect):
        return "destroy"

    # hit player
    if seed_rect.colliderect(player_rect):
        if not power_active:
            lives -= 1
            live_minus.play()
        return "destroy"
    
    if seed_rect.colliderect(ball_rect):
        ball_y = -ball_r
        ball_x = random.randint(ball_r, width - ball_r)
        return "destroy"
        
    return "alive"

green_enemies.append({
    "x": 200,
    "y": 50,
    "speed": 4,
    "fall_speed": 4,
    "last_shot": -1200, 
    "cooldown": 2000
})

def reset_green_enemy(enemy):
    enemy["x"] = random.randint(40, width - 55)
    enemy["y"] = random.randint(-200, -80)
    enemy["speed"] = random.choice([-4, 4])
    enemy["fall_speed"] = random.randint(3, 5)
    enemy["last_shot"] = pygame.time.get_ticks()
    
def create_volcano_burst(enemy):
    burst = {
        "x": enemy["x"] + 20,
        "y": enemy["y"] + 40,
        "width": 55,
        "height": 0,
        "speed": 10,   
        "max_height": height,
        "spawn_time": pygame.time.get_ticks(),
        "life": 1200
    }
    volcano_bursts.append(burst)

def update_volcano_bursts():
    global lives
    for burst in volcano_bursts[:]:
        burst["height"] += burst["speed"]

        top_y = burst["y"] - burst["height"]

        burst_rect = pygame.Rect(
            burst["x"],
            top_y,
            burst["width"],
            burst["height"]
        )

        # player hit
        if burst_rect.colliderect(player_rect):
            volcano_bursts.remove(burst)
            if not power_active:
                lives -= 1
                live_minus.play()
            continue
            
        if burst_rect.colliderect(ball_rect):
            ball_y = -ball_r
            ball_x = random.randint(ball_r, width - ball_r)
            continue

        now = pygame.time.get_ticks()
        if now - burst["spawn_time"] > burst["life"]:
            volcano_bursts.remove(
            burst)
            
def draw_volcano_bursts(win):
    for burst in volcano_bursts:
        pygame.draw.rect(win, (255, 60, 0), (burst["x"], burst["y"] -burst["height"], burst["width"], burst["height"]))
        glow_rect = pygame.Rect(burst["x"]-2, burst["y"]-2, burst["width"]+4, burst["height"]+4)
        pygame.draw.rect(win, (255, 140, 0), glow_rect, 2)

def reset_burst_enemy(enemy):
    enemy["x"] = random.randint(40, width - 40)
    enemy["y"] = random.randint(-300, -80)
    enemy["fall_speed"] = random.randint(3, 5)

def move_burst_enemy(enemy, player_rect):
    # always fall down
    enemy["y"] += enemy["fall_speed"]
    dx = player_rect.centerx - enemy["x"]
    enemy["x"] += int(dx * 0.015)

def burst_hit(enemy):
    global lives, player_s, slow_end_time
    
    # player ko damage
    if not power_active:
        lives -= 1
        live_minus.play()

    # red smoke particles
    for _ in range(25):
        particles.append(
            Particle(
                enemy["x"] + 20,
                enemy["y"] + 20,
                (200, 40, 40)))

arrow_img = extract_arrow(next_stage_img)   

def split_shadow_enemy(enemy):
    enemy["state"] = "splitting"
    enemy["split_progress"] = 0

    cx = enemy["x"]
    cy = enemy["y"]

    real_index = random.choice([0, 1, 2])
    positions = [-300, 0, 300]

    enemy["clones"] = []

    for i, dx in enumerate(positions):
        enemy["clones"].append({
            "x": cx,
            "y": cy,
            "target_dx": dx,
            "is_real": (i == real_index)
        })

    for _ in range(25):
        particles.append(
            Particle(cx, cy, (120, 0, 0))
        )
        
def reset_shadow_enemy(enemy):
    enemy["x"] = width // 2
    enemy["y"] = -120
    enemy["state"] = "single"
    enemy["clones"] = []
        
def move_shadow_clones(enemy):
    if enemy["state"] == "splitting":
        done = True

        for c in enemy["clones"]:
            target_x = enemy["x"] + c["target_dx"]

            if abs(c["x"] - target_x) > 2:
                c["x"] += (target_x - c["x"]) * 0.15
                done = False

            c["y"] += 2

        if done:
            enemy["state"] = "falling"

    elif enemy["state"] == "falling":
        for c in enemy["clones"]:
            c["y"] += 6
            
def shadow_collision(enemy):
    global lives

    for c in enemy["clones"]:
        rect = pygame.Rect(c["x"], c["y"], 55, 55)

        if rect.colliderect(player_rect):
            if c["is_real"]:
                if not power_active:
                    lives -= 1
                    live_minus.play()
            reset_shadow_enemy(enemy)
            return

        if rect.colliderect(border_rect) and c["is_real"]:
            reset_shadow_enemy(enemy)
            return

def shadow_ball_collision(enemy):
    global ball_x, ball_y

    for c in enemy["clones"]:
        rect = pygame.Rect(c["x"], c["y"], 55, 55)

        if rect.colliderect(ball_rect):
            ball_y = -ball_r
            ball_x = random.randint(ball_r, width - ball_r)
            return                     
                      
while run:
    offset_x = 0
    offset_y = 0
    player_x += (player_target_x - player_x) * SMOOTH_SPEED       
    border_rect = pygame.Rect(0,b_y+100 ,width,25)
    player_x = max(0,min(player_x,design_width-player_w))
    p_rect = pygame.Rect(p_x - p_r,p_y - p_r,p_r * 2,p_r * 2)
    player_rect = pygame.Rect(player_x,player_y,player_w,player_h)
    power_rect = pygame.Rect(power_x - power_r,power_y - power_r,power_r * 2,power_r * 2)
    ball_rect = pygame.Rect(ball_x - ball_r,ball_y - ball_r, ball_r * 2, ball_r * 2)
    touch_rect = pygame.Rect(player_rect.x-60,player_rect.y-60,player_w+120,player_h+120)
    attack_button = pygame.Rect(width-200,height-180,180,180)
    e_rect = pygame.Rect(e_x - e_r,e_y - e_r, e_r * 2, e_r * 2)
    e2_rect = pygame.Rect(e2_x - e2_r,e2_y - e2_r, e2_r * 2, e2_r * 2)
    e3_rect = pygame.Rect(e3_x - e3_r,e3_y - e3_r, e3_r * 2, e3_r * 2)
    bonus_rect = pygame.Rect(bonus_x - bonus_r, bonus_y - bonus_r, bonus_r * 2, bonus_r * 2)
    safe_zone_rect = pygame.Rect(safe_zone_x,safe_zone_y,
    SAFE_ZONE_W,SAFE_ZONE_H)
        
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            safe_quit()
        if event.type == pygame.MOUSEBUTTONDOWN:
            result = handle_level_click(
            game_state, levels, event.pos, click_sound)
            if result:
                selected_level = result["selected_level"]
                current_level_num = result["current_level_num"]
                current_level_name = result["current_level_name"]
                game_state = result["game_state"]
                level_click_time = result["click_time"]
            
            if boss_state == "attack" and ammo >= 1 and attack_button.collidepoint(event.pos):
                shoot_sound.play()
                ammo -= 1
                bullet = pygame.Rect(
            player_x + player_w // 2 - 4,player_y, 8, 12)
                bullets.append(bullet)

            if game_state == "ending":
                if level_completed and next_rect.collidepoint(event.pos):
                    current_level_num += 1
                    if current_level_num > MAX_LEVEL:
                        reset_game("menu")
                    else:
                        reset_level(
                current_level_num)
                        game_state = f"level {current_level_num}"
                    gameover_sound_played = False 
                
            if game_state == "ending" and retry_rect.collidepoint(event.pos):
                click_sound.play()
                reset_game( current_level_name)
                
            if (game_state == "level pause" or game_state == "ending") and pause_menu.collidepoint(event.pos):
                click_sound.play()
                reset_game("menu")
                
            if game_state == "level pause" and pause_restart.collidepoint(event.pos):
                click_sound.play()
                reset_game( current_level_name)
                
            if game_state == "level pause" and pause_continue.collidepoint(event.pos):
                click_sound.play()
                paused = False
                game_state = current_level_name
            
            if current_level_name is not None and level_pause.          collidepoint(event.pos):
               click_sound.play()
               paused = True
               game_state = "level pause"
    
            if isinstance(game_state, str) and game_state.startswith("level") and lives == 0:
                game_state = "ending"
    
            if (game_state == "phase 1" or game_state == "phase 2") and quit_rect.collidepoint(event.pos):
                click_sound.play()
                reset_game("menu")
               
            if game_state == "gameover" and menu2_rect.collidepoint(event.pos):
                click_sound.play()
                if score > highscore:
                    highscore = score
                    update_value("highscore", highscore)
                reset_game("menu")
                
            if paused and menu_rect.collidepoint(event.pos):
                click_sound.play()
                if score > highscore:
                    highscore = score
                    update_value("highscore", highscore)
                reset_game("menu")                          
            if (game_state == "play" or power_allowed(current_level_num)) and double > 0 and power2_use.collidepoint(event.pos) and not paused:
                if p_a == False:
                    powe_sound.play()
                    power2_ready_time = pygame.time.get_ticks() + POWER2_COOLDOWN
                    double -= 1
                    update_value("double", double)
                    power2_duration =  buy_power_time
                    p_end_time = pygame.time.get_ticks() + power2_duration
                    p_a = True
                    
            if game_state == "phase 1" and next_stage.collidepoint(event.pos):
                click_sound.play()
                game_state = "phase 2"
                
            if game_state == "phase 2" and previous_stage.collidepoint(event.pos):
                click_sound.play()
                game_state = "phase 1"
                
            if game_state == "menu":
                if h_rect.collidepoint(event.pos):
                    click_sound.play()
                    btn_effect_active = True
                    btn_effect_start = pygame.time.get_ticks()
                    btn_effect_action = "how to play"
                    btn_effect_rect = h_rect
                    btn_effect_img = h_img
                    
                elif level_rect.collidepoint(event.pos):
                    click_sound.play()
                    btn_effect_active = True
                    btn_effect_start = pygame.time.get_ticks()
                    btn_effect_action = "phase 1"
                    btn_effect_rect = level_rect
                    btn_effect_img = level_img
                
                elif play_rect.collidepoint(event.pos):
                    click_sound.play()
                    btn_effect_active = True
                    btn_effect_start = pygame.time.get_ticks()
                    btn_effect_action = "play"
                    btn_effect_rect = play_rect
                    btn_effect_img = play_img
                        
                elif cut_rect.collidepoint(event.pos):
                    click_sound.play()
                    btn_effect_active = True
                    btn_effect_start = pygame.time.get_ticks()
                    btn_effect_action = "quit"
                    btn_effect_rect = cut_rect
                    btn_effect_img = Quit_img
                    safe_quit()
                    
                elif shop_rect.collidepoint(event.pos):
                    click_sound.play()
                    btn_effect_active = True
                    btn_effect_start = pygame.time.get_ticks()
                    btn_effect_action = "shop"
                    btn_effect_rect = shop_rect
                    btn_effect_img = shop_img
                
            if (game_state == "play" or power_allowed(current_level_num)) and power1 >= 1 and power1_use.collidepoint(event.pos) and not paused:
                if power_active == False:
                    power1_sound.play()
                    power_ready_time = pygame.time.get_ticks() + POWER_COOLDOWN
                    power1 -= 1
                    update_value(
                    "invincible", power1)
                    power_duration = buy_power_time
                    power_end_time = pygame.time.get_ticks() + power_duration
                    power1_sound.play()
                    power_active = True
                     
            if game_state == "shop" and Power2_buy_rect.collidepoint(event.pos):
                    if coins >= 40:
                        money_sound.play()
                        coins -= 40
                        double += 1
                        update_value("coins", coins)
                        update_value("double", double)
                    
            if game_state == "shop":
                if Power_buy_rect.collidepoint(event.pos):
                    if coins >= 50:
                        money_sound.play()
                        coins -= 50
                        power1 += 1
                        update_value("coins", coins)
                        update_value(
                        "invincible", 
                         power1)
    
            if game_state == "gameover" and over_rect.collidepoint(event.pos):
                click_sound.play()     
                safe_quit()
                
            if paused and leave_rect.collidepoint(event.pos):
                click_sound.play()
                if score > highscore:
                    highscore = score
                    update_value("highscore", highscore)
                safe_quit()
                
            if (game_state == "how to play"  or game_state == "shop") and quit_rect.collidepoint(event.pos):
                click_sound.play()
                game_state = "menu"
                
            if paused and restart_rect.collidepoint(event.pos):
                click_sound.play() 
                if score > highscore:
                    highscore = score
                    update_value("highscore", highscore)
         
                reset_game("play")
                
            if game_state == "gameover" and restart1_rect.collidepoint(event.pos):
                click_sound.play() 
                reset_game("play")
                
            if paused and continue_rect.collidepoint(event.pos):
                click_sound.play() 
                paused = False
                        
            if (game_state == "play" or current_level_num != None) and not paused:
                if touch_rect.collidepoint(event.pos):
                    drag = True
        if event.type == pygame.MOUSEMOTION:
            if drag and (game_state == "play" or current_level_num != None) and not paused:
                mx, _ = event.pos
                player_target_x = mx - player_w // 2
                player_x = max(0, min(player_x, width - player_w))
                player_target_x = max(0, min(player_target_x, width - player_w))

        if event.type == pygame.MOUSEBUTTONUP:
            drag = False
            shoot_pressed = False
            
            if game_state == "play" and PAUSE_BTN.collidepoint(event.pos):
                click_sound.play()  
                paused = not paused
                
                if paused:
                    pause_time = pygame.time.get_ticks()
                    if power_active:
                        power_remaining = power_end_time - pause_time
                    if p_a:
                        p_remaining = p_end_time - pause_time

                else:
                    now = pygame.time.get_ticks()
                    if power_active:
                        power_end_time = now + power_remaining
                    if p_a:
                        p_end_time = now + p_remaining
        
        if event.type == POWER1_SOUND_STOP:
            power1_sound.stop()
            pygame.time.set_timer(POWER1_SOUND_STOP, 0)
            power1_sound_playing = False
    
    for bullet in bullets[:]:
        bullet.y -= attack_s
        if bullet.bottom < 0:
            bullets.remove(bullet)
    
    if btn_effect_active:
        if pygame.time.get_ticks() - btn_effect_start > 150:
            btn_effect_active = False

            if btn_effect_action == "play":
                reset_game("play")
                game_state = "play"

            elif btn_effect_action == "phase 1":
                game_state = "phase 1"

            elif btn_effect_action == "shop":
                game_state = "shop"
             
            elif btn_effect_action == "how to play":
                game_state = "how to play"
                
            elif btn_effect_action == "quit":
                safe_quit()
    
    if p_a:
        color = (50,150,255, 100)
        
    elif power_active:
        color = (0,200,0, 100) 
        
    else:
        color = (255,255,0, 100)
        
    if game_state == "level intro":
        win.fill(white)
        pygame.mixer.music.stop()
        now = pygame.time.get_ticks()
        elapsed = now - intro_start_time

        if elapsed < 2000:
            level_name = LEVEL_NAMES[current_level_num]
            text = menu_font.render(level_name, True, black)
            win.blit(text, (width//2 - text.get_width()//2, 260))

            if not played_level_name:
                level_voice[
            current_level_num].play()
                played_level_name = True

        else:
            countdown_time = (elapsed - 2000) // 1000
            number = 3 - countdown_time

            if number > 0:
                count_text = menu_font.render(str(number), True, black)
                win.blit(count_text,
                     (width//2 - count_text.get_width()//2, 260))

                if number in count_sounds and not played_counts[number]:
                    count_sounds[number].play()
                    played_counts[number] = True

            else:
                start_text = menu_font.render("GO!", True, (0, 200, 0))
                win.blit(start_text,
                     (width//2 - start_text.get_width()//2, 260))

                if not played_go:
                    go_sound.play()
                    played_go = True

            if elapsed > 5500:
                game_state = current_level_name
                pygame.mixer.music.play(-1)

        pygame.display.update()
        clock.tick(FPS)
        continue
    
    if game_state == "level clicked":
        lvl = selected_level
        win.blit(levels[lvl]["clicked_img"], levels[lvl]["rect"])
        now = pygame.time.get_ticks()
        if now - level_click_time >= CLICK_TIME:
            intro_start_time = now
            intro_phase = "title"
            played_level_name = False
            played_counts = {3: False, 2: False, 1: False}
            played_go = False
            game_state = "level intro"
          
    if game_state == "level 1":
        current_level_name = "level 1"
        current_level_num = 1
        if not paused:
            ball_s = 6
            s_limit = 9.8
            bg_y1 += bg_speed
            bg_y2 += bg_speed
            if bg_y1 >= height:
                bg_y1 = -height
            
            if bg_y2 >= height:
                bg_y2 = -height
            ball_y += ball_s
            
            power_y += power_speed
            p_y += p_s           
            
            if player_rect.colliderect(ball_rect):
                for _ in range(12):
                    particles.append(
            Particle(ball_x, ball_y, (255, 80, 80)))
                if not p_a:
                    score += 1
                    spawn_damage_popup(
                    damage_popups,
                    "+ 1",
                    200,
                    20,
                    (255, 80, 80)) 
                    coins += 1
                    ball_y = -ball_r
                    ball_x = random.randint(ball_r,width - ball_r)
                    if ball_s >= s_limit:
                        ball_s = 10
                        catch_sound.play()
                    if ball_s <= s_limit:
                        ball_s += 0.2    
                        catch_sound.play()
                 
                if  p_a:
                    score += 2
                    spawn_damage_popup(
                    damage_popups,
                    "+ 2",
                    200,
                    20,
                    (255, 80, 80))
                    coins += 2
                    ball_y = -ball_r
                    ball_x = random.randint(ball_r,width - ball_r)
                    if ball_s >= s_limit:
                        ball_s = 10
                        power2_sound.play()
                    if ball_s <= s_limit:
                        ball_s += 0.2   
                        power2_sound.play()
            
            for rect in boss_enemy_rects:
                rect.y += 8
    
            if player_rect.colliderect(power_rect):
                for _ in range(15):
                    particles.append(
        Particle(power_x, power_y, (0, 200, 0))
    )
                power_duration = 5000   
                power_end_time = pygame.time.get_ticks() + power_duration
                power_active = True
                power_y = -5000
                power_x = random.randint(power_r, width - power_r)
                if not power1_sound_playing:
                    power1_sound.play()
                    pygame.time.set_timer(POWER1_SOUND_STOP, 6000)
                    power1_sound_playing = True
                    
            if ball_rect.colliderect(e_rect):
                for _ in range(15):
                    particles.append(
        Particle(e_x, e_y, red)
    )
                ball_y = -ball_r
                ball_x = random.randint(ball_r,width - ball_r)
                 
            if player_rect.colliderect(p_rect):
                for _ in range(15):
                    particles.append(
            Particle(p_x, p_y, (50, 150, 255))
    )   
                powe_sound.play()
                p_a = True
                power2_duration = POWER_TIME
                p_end_time = pygame.time.       get_ticks() + POWER_TIME
                p_y = -3000
                p_x = random.randint(p_r, width - p_r)
                
            if power_active and pygame.time.get_ticks() > power_end_time:
                power_active = False
        
            if p_a and pygame.time.get_ticks() > p_end_time:
                p_a = False
        
            if player_rect.colliderect(e_rect):
                if power_active:
                    e_y = -e_r * 1.5
                    e_x = random.randint(e_r, width - e_r)
                if not power_active:
                    e_y = -e_r * 1.5
                    live_minus.play()
                    lives -= 1
                    
            if border_rect.colliderect(p_rect):
                p_y = -3000
                p_x = random.randint(p_r, width - p_r)                                             
            if border_rect.colliderect(ball_rect):
                if power_active:
                    ball_y = -ball_r
                    ball_x = random.randint(ball_r, width - ball_r)
                    if ball_s >= s_limit:
                        ball_s = 10
                    if ball_s <= s_limit:
                        ball_s += 0.2   
                
                if not power_active:
                    lives -= 1
                    ball_y = -ball_r
                    ball_x = random.randint(ball_r, width - ball_r)
                    live_minus.play()
                    if ball_s >= s_limit:
                        ball_s = 10
                    if ball_s <= s_limit:
                        ball_s += 0.2   
                
            if border_rect.colliderect(power_rect):
                power_y = -5000
                power_x = random.randint(power_r, width - power_r)   
              
            if score >= 15:
                e_y += e_s
                                           
            if border_rect.colliderect(e_rect):
                e_y = -e_r * 2
                e_x = random.randint(e_r,width - e_r)
            
            if score >= 20 and not level_finished:
                level_finished = True
                unlock_next_level(
                current_level_num)
                game_state = "ending"
            
            if lives == 0:
                game_state = "ending"
                  
            if p_a:
                color = (50,150,255, 100)
        
            elif power_active:
                color = (0,200,0, 100) 
        
            else:
                 color = (255,255,0, 100) 
            
            win.fill(white)
            win.blit(bg_img, (0, bg_y1))
            win.blit(bg_img, (0, bg_y2))
            win.blit(border_img, (0, b_y+100)) 
            current_bar_y=POWER_BAR_Y
            pygame.draw.rect(win, (200,200,200), level_pause)
            pause_txt = font.render("| |", True, black)
            win.blit(pause_txt, (level_pause.x+1.5 , level_pause.y))
            
            player_trail.append((player_x, player_y)) 
            if len(player_trail) > MAX_TRAIL:
                player_trail.pop(0)    
            for i, pos in enumerate(player_trail):
                alpha = int(255 * (i / MAX_TRAIL))
                trail_surf = pygame.Surface((player_w, player_h), pygame.SRCALPHA)
                trail_surf.fill(color)  
                win.blit(trail_surf, pos)   
            
            draw_damage_popups(win, damage_popups, font_small) 
            if p_a:
                win.blit(blue_img, (player_x, player_y))
            elif power_active:
                win.blit(green_img, (player_x, player_y))
            else:
                win.blit(slide_img, (player_x, player_y))              
                    
            if power_active:
                win.blit(font.render("INVINCIBLE", True, (0,200,0)),
             (POWER_BAR_X , current_bar_y - 38))
             
            if power_active:
                remaining = max(0, power_end_time - pygame.time.get_ticks())

                progress = remaining / power_duration
                progress = max(0, min(1, progress))

                bar_width = int(POWER_BAR_W * progress)

                pygame.draw.rect(
            win, (180, 180, 180),
        (POWER_BAR_X, current_bar_y, POWER_BAR_W, POWER_BAR_H)
    )

                pygame.draw.rect(
        win, (0, 220, 0),
        (POWER_BAR_X, current_bar_y, bar_width, POWER_BAR_H)
    )
    
                current_bar_y += POWER_BAR_H + 10

                if remaining <= 0:
                    power_active = False
                
        if p_a:
            win.blit(font.render("2 × score", True, blue),
             (POWER_BAR_X , POWER_BAR_Y+80))
    
        if p_a:
            remaining = max(0, p_end_time - pygame.time.get_ticks())

            progress = remaining / power2_duration
            
            progress = max(0, min(1, progress))

            bar_width = int(POWER_BAR_W * progress)

            pygame.draw.rect(
        win, (180, 180, 180),
        (POWER_BAR_X, current_bar_y+20, POWER_BAR_W, POWER_BAR_H)
    )

            pygame.draw.rect(
        win, (50, 150, 255),  
        (POWER_BAR_X, current_bar_y+20, bar_width, POWER_BAR_H)
    )

            if remaining <= 0:
                p_a = False
           
        if power_active:
            cx = player_x + player_w // 2
            cy = player_y + player_h // 2            
            draw_glow(win, (cx, cy), 100, (0, 120, 255), 80)
                        
        for i in range(lives):
             win.blit(heart_img, (width - (i + 1) * 45 - 20, 20))
      
        for p in particles[:]:
            p.update()
            p.draw(win)
            if p.life <= 0:
                particles.remove(p)
        
        target_text = font.render(f"Target: {20}",True,black)
        win.blit(target_text,(width-230,70))
        win.blit(power_img, (power_x - 20, power_y - 20))
        
        win.blit(power2_img, (p_x - 20, p_y - 20))     
        win.blit(ball_img, (ball_x - 25, ball_y - 25))
        
        win.blit(enemy_img, (e_x - 25, e_y - 25)) 
  
        score_text = font.render(f"score: {score}", True, black)
        win.blit(score_text, (30,30))
        pygame.display.update()
        clock.tick(FPS)
        continue
    
    if game_state == "level 3":
        current_level_name = "level 3"
        current_level_num = 3
        if not paused:
            ball_s = 15
            s_limit = 18
            bg_y1 += bg_speed
            bg_y2 += bg_speed
            if bg_y1 >= height:
                bg_y1 = -height
            
            if bg_y2 >= height:
                bg_y2 = -height
            ball_y += ball_s
            
            power_y += power_speed
            p_y += p_s           
            
            if score >= 15 and not enemy2_active:
                enemy2_active = True
                e2_y = -e2_r * 2
                e2_x = random.randint(e2_r, width - e2_r)
            
            if enemy2_active:
                e2_y += e2_speed
                e2_x += e2_x_speed

                if e2_x <= 0 or e2_x >= width - e2_r:
                    e2_x_speed *= -1

                if e2_y > height:
                    e2_y = -e2_r * 2
                    e2_x = random.randint(e2_r, width - e2_r)
        
            if player_rect.colliderect(ball_rect):
                for _ in range(12):
                    particles.append(
            Particle(ball_x, ball_y, (255, 80, 80)))
                if not p_a:
                    score += 1
                    spawn_damage_popup(
                    damage_popups,
                    "+ 1",
                    200,
                    20,
                    (255, 80, 80)) 
                    coins += 1
                    ball_y = -ball_r
                    ball_x = random.randint(ball_r,width - ball_r)
                    if ball_s >= s_limit:
                        ball_s = 18
                        catch_sound.play()
                    if ball_s <= s_limit:
                        ball_s += 0.2    
                        catch_sound.play()
                 
                if  p_a:
                    score += 2
                    spawn_damage_popup(
                    damage_popups,
                    "+ 2",
                    200,
                    20,
                    (255, 80, 80))
                    coins += 2
                    ball_y = -ball_r
                    ball_x = random.randint(ball_r,width - ball_r)
                    if ball_s >= s_limit:
                        ball_s = 18
                        power2_sound.play()
                    if ball_s <= s_limit:
                        ball_s += 0.2   
                        power2_sound.play()
            
            if player_rect.colliderect(power_rect):
                for _ in range(15):
                    particles.append(
        Particle(power_x, power_y, (0, 200, 0))
    )
                power_duration = 4000   
                power_end_time = pygame.time.get_ticks() + power_duration
                power_active = True
                power_y = -5000
                power_x = random.randint(power_r, width - power_r)
                if not power1_sound_playing:
                    power1_sound.play()
                    pygame.time.set_timer(POWER1_SOUND_STOP, 4000)
                    power1_sound_playing = True
                    
            if ball_rect.colliderect(e_rect):
                for _ in range(15):
                    particles.append(
        Particle(e_x, e_y, red)
    )
                ball_y = -ball_r
                ball_x = random.randint(ball_r,width - ball_r)
            
            if ball_rect.colliderect(e2_rect):
                for _ in range(15):
                    particles.append(
        Particle(e2_x, e2_y, red)
    )
                ball_y = -ball_r
                ball_x = random.randint(ball_r,width - ball_r)
                 
            if player_rect.colliderect(p_rect):
                for _ in range(15):
                    particles.append(
            Particle(p_x, p_y, (50, 150, 255))
    )   
                powe_sound.play()
                p_a = True
                power2_duration = 4000
                p_end_time = pygame.time.       get_ticks() + POWER_TIME
                p_y = -3000
                p_x = random.randint(p_r, width - p_r)
                
            if power_active and pygame.time.get_ticks() > power_end_time:
                power_active = False
        
            if p_a and pygame.time.get_ticks() > p_end_time:
                p_a = False
        
            if player_rect.colliderect(e_rect):
                if power_active:
                    e_y = -e_r * 1.5
                    e_x = random.randint(e_r, width - e_r)
                if not power_active:
                    e_y = -e_r * 1.5
                    live_minus.play()
                    lives -= 1
           
            if player_rect.colliderect(e2_rect):
                if power_active:
                    e2_y = -e2_r * 1.5
                    e2_x = random.randint(e2_r, width - e2_r)
                if not power_active:
                    e2_y = -e2_r * 1.5
                    live_minus.play()
                    lives -= 1
                             
            if border_rect.colliderect(p_rect):
                p_y = -3000
                p_x = random.randint(p_r, width - p_r)                                             
            if border_rect.colliderect(ball_rect):
                if power_active:
                    ball_y = -ball_r
                    ball_x = random.randint(ball_r, width - ball_r)
                    if ball_s >= s_limit:
                        ball_s = 13
                    if ball_s <= s_limit:
                        ball_s += 0.2   
                
                if not power_active:
                    lives -= 1
                    ball_y = -ball_r
                    ball_x = random.randint(ball_r, width - ball_r)
                    live_minus.play()
                    if ball_s >= s_limit:
                        ball_s = 18
                    if ball_s <= s_limit:
                        ball_s += 0.2   
                
            if border_rect.colliderect(power_rect):
                power_y = -5000
                power_x = random.randint(power_r, width - power_r)   
              
            if score >= 5:
                e_y += e_s
                
            if score >= 15:
                e_y += e_s
                e_x += random.choice([-3, 3]) * 2
                e_x = max(0, min(e_x, width - e_r))
                                           
            if border_rect.colliderect(e_rect):
                e_y = -e_r * 2
                e_x = random.randint(e_r,width - e_r)
            
            if border_rect.colliderect(e2_rect):
                e2_y = -e_r * 2
                e2_x = random.randint(e2_r,width - e2_r)
            
            if score >= 60 and not level_finished:
                level_finished = True
                unlock_next_level(
                current_level_num)
                game_state = "ending"
            
            if lives == 0:
                game_state = "ending"
                  
            if p_a:
                color = (50,150,255, 100)
        
            elif power_active:
                color = (0,200,0, 100) 
        
            else:
                 color = (255,255,0, 100) 
            
            win.fill(white)
            win.blit(bg_img, (0, bg_y1))
            win.blit(bg_img, (0, bg_y2))
            win.blit(border_img, (0, b_y+100)) 
            current_bar_y=POWER_BAR_Y
            pygame.draw.rect(win, (200,200,200), level_pause)
            pause_txt = font.render("| |", True, black)
            win.blit(pause_txt, (level_pause.x+1.5 , level_pause.y))
    
            player_trail.append((player_x, player_y)) 
            if len(player_trail) > MAX_TRAIL:
                player_trail.pop(0) 
            for i, pos in enumerate(player_trail):
                alpha = int(255 * (i / MAX_TRAIL))
                trail_surf = pygame.Surface((player_w, player_h), pygame.SRCALPHA)
                trail_surf.fill(color)  
                win.blit(trail_surf, pos)  
            
            draw_damage_popups(win, damage_popups, font_small)  
            if p_a:
                win.blit(blue_img, (player_x, player_y))
            elif power_active:
                win.blit(green_img, (player_x, player_y))
            else:
                win.blit(slide_img, (player_x, player_y))              
                    
            if power_active:
                win.blit(font.render("INVINCIBLE", True, (0,200,0)),
             (POWER_BAR_X , current_bar_y - 38))
             
            if power_active:
                remaining = max(0, power_end_time - pygame.time.get_ticks())

                progress = remaining / power_duration
                progress = max(0, min(1, progress))

                bar_width = int(POWER_BAR_W * progress)

                pygame.draw.rect(
            win, (180, 180, 180),
        (POWER_BAR_X, current_bar_y, POWER_BAR_W, POWER_BAR_H)
    )

                pygame.draw.rect(
        win, (0, 220, 0),
        (POWER_BAR_X, current_bar_y, bar_width, POWER_BAR_H)
    )
    
                current_bar_y += POWER_BAR_H + 10

                if remaining <= 0:
                    power_active = False
                
        if p_a:
            win.blit(font.render("2 × score", True, blue),
             (POWER_BAR_X , POWER_BAR_Y+80))
    
        if p_a:
            remaining = max(0, p_end_time - pygame.time.get_ticks())

            progress = remaining / power2_duration
            
            progress = max(0, min(1, progress))

            bar_width = int(POWER_BAR_W * progress)

            pygame.draw.rect(
        win, (180, 180, 180),
        (POWER_BAR_X, current_bar_y+20, POWER_BAR_W, POWER_BAR_H)
    )

            pygame.draw.rect(
        win, (50, 150, 255),  
        (POWER_BAR_X, current_bar_y+20, bar_width, POWER_BAR_H)
    )

            if remaining <= 0:
                p_a = False
            
        if power_active:
            cx = player_x + player_w // 2
            cy = player_y + player_h // 2            
            draw_glow(win, (cx, cy), 100, (0, 120, 255), 80)
                        
        for i in range(lives):
             win.blit(heart_img, (width - (i + 1) * 45 - 20, 20))
      
        for p in particles[:]:
            p.update()
            p.draw(win)
            if p.life <= 0:
                particles.remove(p)
                
        target_text = font.render(f"Target: {60}",True,black)
        win.blit(target_text,(width-230,70))
        
        win.blit(power_img, (power_x - 20, power_y - 20))
        
        win.blit(power2_img, (p_x - 20, p_y - 20))     
        win.blit(ball_img, (ball_x - 25, ball_y - 25))
        
        win.blit(enemy_img, (e_x - 25, e_y - 25)) 
        
        win.blit(enemy2_img, e2_rect) 
  
        score_text = font.render(f"score: {score}", True, black)
        win.blit(score_text, (30,30))
        pygame.display.update()
        clock.tick(FPS)
        continue
    
    if game_state == "level 2":
        current_level_name = "level 2"
        current_level_num = 2
        if not paused:
            ball_s = 10
            s_limit = 13
            bg_y1 += bg_speed
            bg_y2 += bg_speed
            if bg_y1 >= height:
                bg_y1 = -height
            
            if bg_y2 >= height:
                bg_y2 = -height
            ball_y += ball_s
            
            power_y += power_speed
            p_y += p_s           
            
            if player_rect.colliderect(ball_rect):
                for _ in range(12):
                    particles.append(
            Particle(ball_x, ball_y, (255, 80, 80)))
                if not p_a:
                    score += 1
                    spawn_damage_popup(
                    damage_popups,
                    "+ 1",
                    200,
                    20,
                    (255, 80, 80))
                    coins += 1
                    ball_y = -ball_r
                    ball_x = random.randint(ball_r,width - ball_r)
                    if ball_s >= s_limit:
                        ball_s = 13
                        catch_sound.play()
                    if ball_s <= s_limit:
                        ball_s += 0.2    
                        catch_sound.play()
                 
                if  p_a:
                    score += 2
                    spawn_damage_popup(
                    damage_popups,
                    "+ 2",
                    200,
                    20,
                    (255, 80, 80))
                    coins += 2
                    ball_y = -ball_r
                    ball_x = random.randint(ball_r,width - ball_r)
                    if ball_s >= s_limit:
                        ball_s = 13
                        power2_sound.play()
                    if ball_s <= s_limit:
                        ball_s += 0.2   
                        power2_sound.play()
            
            if player_rect.colliderect(power_rect):
                for _ in range(15):
                    particles.append(
        Particle(power_x, power_y, (0, 200, 0))
    )
                power_duration = 4000   
                power_end_time = pygame.time.get_ticks() + power_duration
                power_active = True
                power_y = -5000
                power_x = random.randint(power_r, width - power_r)
                if not power1_sound_playing:
                    power1_sound.play()
                    pygame.time.set_timer(POWER1_SOUND_STOP, 4000)
                    power1_sound_playing = True
                    
            if ball_rect.colliderect(e_rect):
                for _ in range(15):
                    particles.append(
        Particle(e_x, e_y, red)
    )
                ball_y = -ball_r
                ball_x = random.randint(ball_r,width - ball_r)
                 
            if player_rect.colliderect(p_rect):
                for _ in range(15):
                    particles.append(
            Particle(p_x, p_y, (50, 150, 255))
    )   
                powe_sound.play()
                p_a = True
                power2_duration = POWER_TIME
                p_end_time = pygame.time.       get_ticks() + POWER_TIME
                p_y = -3000
                p_x = random.randint(p_r, width - p_r)
                
            if power_active and pygame.time.get_ticks() > power_end_time:
                power_active = False
        
            if p_a and pygame.time.get_ticks() > p_end_time:
                p_a = False
        
            if player_rect.colliderect(e_rect):
                if power_active:
                    e_y = -e_r * 1.5
                    e_x = random.randint(e_r, width - e_r)
                if not power_active:
                    e_y = -e_r * 1.5
                    live_minus.play()
                    lives -= 1
                    
            if border_rect.colliderect(p_rect):
                p_y = -3000
                p_x = random.randint(p_r, width - p_r)                                             
            if border_rect.colliderect(ball_rect):
                if power_active:
                    ball_y = -ball_r
                    ball_x = random.randint(ball_r, width - ball_r)
                    if ball_s >= s_limit:
                        ball_s = 13
                    if ball_s <= s_limit:
                        ball_s += 0.2   
                
                if not power_active:
                    lives -= 1
                    ball_y = -ball_r
                    ball_x = random.randint(ball_r, width - ball_r)
                    live_minus.play()
                    if ball_s >= s_limit:
                        ball_s = 13
                    if ball_s <= s_limit:
                        ball_s += 0.2   
                
            if border_rect.colliderect(power_rect):
                power_y = -5000
                power_x = random.randint(power_r, width - power_r)   
              
            if score >= 8 and score <= 14:
                e_y += e_s
                
            if score >= 15:
                e_y += e_s
                e_x += random.choice([-2, 2]) * 2
                                           
            if border_rect.colliderect(e_rect):
                e_y = -e_r * 2
                e_x = random.randint(e_r,width - e_r)
            
            if score >= 30 and not level_finished:
                level_finished = True
                unlock_next_level(
                current_level_num)
                game_state = "ending"
            
            if lives == 0:
                game_state = "ending"
                  
            if p_a:
                color = (50,150,255, 100)
        
            elif power_active:
                color = (0,200,0, 100) 
        
            else:
                 color = (255,255,0, 100) 
            
            win.fill(white)
            win.blit(bg_img, (0, bg_y1))
            win.blit(bg_img, (0, bg_y2))
            win.blit(border_img, (0, b_y+100)) 
            current_bar_y=POWER_BAR_Y
            pygame.draw.rect(win, (200,200,200), level_pause)
            pause_txt = font.render("| |", True, black)
            win.blit(pause_txt, (level_pause.x+1.5 , level_pause.y))
            
            player_trail.append((player_x, player_y)) 
            if len(player_trail) > MAX_TRAIL:
                player_trail.pop(0)    
            for i, pos in enumerate(player_trail):
                alpha = int(255 * (i / MAX_TRAIL))
                trail_surf = pygame.Surface((player_w, player_h), pygame.SRCALPHA)
                trail_surf.fill(color)  
                win.blit(trail_surf, pos)   
            
            draw_damage_popups(win, damage_popups, font_small)    
            if p_a:
                win.blit(blue_img, (player_x, player_y))
            elif power_active:
                win.blit(green_img, (player_x, player_y))
            else:
               win.blit(slide_img, (player_x, player_y))
                      
            if power_active:
                win.blit(font.render("INVINCIBLE", True, (0,200,0)),
             (POWER_BAR_X , current_bar_y - 38))
             
            if power_active:
                remaining = max(0, power_end_time - pygame.time.get_ticks())

                progress = remaining / power_duration
                progress = max(0, min(1, progress))

                bar_width = int(POWER_BAR_W * progress)

                pygame.draw.rect(
            win, (180, 180, 180),
        (POWER_BAR_X, current_bar_y, POWER_BAR_W, POWER_BAR_H)
    )

                pygame.draw.rect(
        win, (0, 220, 0),
        (POWER_BAR_X, current_bar_y, bar_width, POWER_BAR_H)
    )
    
                current_bar_y += POWER_BAR_H + 10

                if remaining <= 0:
                    power_active = False
                
        if p_a:
            win.blit(font.render("2 × score", True, blue),
             (POWER_BAR_X , POWER_BAR_Y+80))
    
        if p_a:
            remaining = max(0, p_end_time - pygame.time.get_ticks())

            progress = remaining / power2_duration
            
            progress = max(0, min(1, progress))

            bar_width = int(POWER_BAR_W * progress)

            pygame.draw.rect(
        win, (180, 180, 180),
        (POWER_BAR_X, current_bar_y+20, POWER_BAR_W, POWER_BAR_H)
    )

            pygame.draw.rect(
        win, (50, 150, 255),  
        (POWER_BAR_X, current_bar_y+20, bar_width, POWER_BAR_H)
    )

            if remaining <= 0:
                p_a = False
            
        if power_active:
            cx = player_x + player_w // 2
            cy = player_y + player_h // 2            
            draw_glow(win, (cx, cy), 100, (0, 120, 255), 80)
                        
        for i in range(lives):
             win.blit(heart_img, (width - (i + 1) * 45 - 20, 20))
      
        for p in particles[:]:
            p.update()
            p.draw(win)
            if p.life <= 0:
                particles.remove(p)
         
        target_text = font.render(f"Target: {30}",True,black)
        win.blit(target_text,(width-230,70))
        
        win.blit(power_img, (power_x - 20, power_y - 20))
        
        win.blit(power2_img, (p_x - 20, p_y - 20))     
        win.blit(ball_img, (ball_x - 25, ball_y - 25))
        
        win.blit(enemy_img, (e_x - 25, e_y - 25))
        win.blit(enemy_img, (e2_x - 25, e2_y - 25))  
  
        score_text = font.render(f"score: {score}", True, black)
        win.blit(score_text, (30,30))
        pygame.display.update()
        clock.tick(FPS)
        continue
    
    
    if game_state == "level 5":
        current_level_name = "level 5"
        current_level_num = 5
        if not paused:
            ball_s = 18
            s_limit = 21
            bg_y1 += bg_speed
            bg_y2 += bg_speed
            if bg_y1 >= height:
                bg_y1 = -height
            
            if bg_y2 >= height:
                bg_y2 = -height
            ball_y += ball_s
            
            power_y += power_speed
            p_y += p_s   
                    
            if score >= 10 and not enemy3_active:
                enemy3_active = True
                e3_y = -e3_r * 2
                e3_x = random.randint(e3_r, width - e3_r)
            
            if enemy3_active:
                e3_y += e3_speed
                e3_x += e3_x_speed

                if e3_x <= 0 or e3_x >= width - e3_r:
                    e3_x_speed *= -1

                if e3_y > height:
                    e3_y = -e3_r * 2
                    e3_x = random.randint(e3_r, width - e3_r)
                    
            if player_rect.colliderect(ball_rect):
                for _ in range(12):
                    particles.append(
            Particle(ball_x, ball_y, (255, 80, 80)))
                if not p_a:
                    score += 1
                    spawn_damage_popup(
                    damage_popups,
                    "+ 1",
                    200,
                    20,
                    (255, 80, 80))
                    coins += 1
                    ball_y = -ball_r
                    ball_x = random.randint(ball_r,width - ball_r)
                    if ball_s >= s_limit:
                        ball_s = 21
                        catch_sound.play()
                    if ball_s <= s_limit:
                        ball_s += 0.2    
                        catch_sound.play()
                 
                if  p_a:
                    score += 2
                    spawn_damage_popup(
                    damage_popups,
                    "+ 2",
                    200,
                    20,
                    (255, 80, 80))
                    coins += 2
                    ball_y = -ball_r
                    ball_x = random.randint(ball_r,width - ball_r)
                    if ball_s >= s_limit:
                        ball_s = 21
                        power2_sound.play()
                    if ball_s <= s_limit:
                        ball_s += 0.2   
                        power2_sound.play()
            
            if player_rect.colliderect(power_rect):
                for _ in range(15):
                    particles.append(
        Particle(power_x, power_y, (0, 200, 0))
    )
                power_duration = 4000   
                power_end_time = pygame.time.get_ticks() + power_duration
                power_active = True
                power_y = -5000
                power_x = random.randint(power_r, width - power_r)
                if not power1_sound_playing:
                    power1_sound.play()
                    pygame.time.set_timer(POWER1_SOUND_STOP, 4000)
                    power1_sound_playing = True
                    
            if ball_rect.colliderect(e_rect):
                for _ in range(15):
                    particles.append(
        Particle(e_x, e_y, red)
    )
                ball_y = -ball_r
                ball_x = random.randint(ball_r,width - ball_r)
            
            if ball_rect.colliderect(e2_rect):
                for _ in range(15):
                    particles.append(
        Particle(e2_x, e2_y, red)
    )
                ball_y = -ball_r
                ball_x = random.randint(ball_r,width - ball_r)
                
            if ball_rect.colliderect(e3_rect):
                for _ in range(15):
                    particles.append(
        Particle(e3_x, e3_y, red)
    )
                ball_y = -ball_r
                ball_x = random.randint(ball_r,width - ball_r)
                   
            if player_rect.colliderect(p_rect):
                for _ in range(15):
                    particles.append(
            Particle(p_x, p_y, (50, 150, 255))
    )   
                powe_sound.play()
                p_a = True
                power2_duration = 4000
                p_end_time = pygame.time.       get_ticks() + POWER_TIME
                p_y = -3000
                p_x = random.randint(p_r, width - p_r)
                
            if power_active and pygame.time.get_ticks() > power_end_time:
                power_active = False
        
            if p_a and pygame.time.get_ticks() > p_end_time:
                p_a = False
        
            if player_rect.colliderect(e_rect):
                if power_active:
                    e_y = -e_r * 1.5
                    e_x = random.randint(e_r, width - e_r)
                if not power_active:
                    e_y = -e_r * 1.5
                    live_minus.play()
                    lives -= 1
           
            if player_rect.colliderect(e2_rect):
                if power_active:
                    e2_y = -e2_r * 1.5
                    e2_x = random.randint(e2_r, width - e2_r)
                if not power_active:
                    e2_y = -e2_r * 1.5
                    live_minus.play()
                    lives -= 1
                    
            if player_rect.colliderect(e3_rect):
                if power_active:
                    e3_y = -e3_r * 1.5
                    e3_x = random.randint(e3_r, width - e3_r)
                if not power_active:
                    e3_y = -e3_r * 1.5
                    live_minus.play()
                    lives -= 1
                                    
            if border_rect.colliderect(p_rect):
                p_y = -3000
                p_x = random.randint(p_r, width - p_r)                                             
            if border_rect.colliderect(ball_rect):
                if power_active:
                    ball_y = -ball_r
                    ball_x = random.randint(ball_r, width - ball_r)
                    if ball_s >= s_limit:
                        ball_s = 21
                    if ball_s <= s_limit:
                        ball_s += 0.2   
                
                if not power_active:
                    lives -= 1
                    ball_y = -ball_r
                    ball_x = random.randint(ball_r, width - ball_r)
                    live_minus.play()
                    if ball_s >= s_limit:
                        ball_s = 21
                    if ball_s <= s_limit:
                        ball_s += 0.2   
                
            if border_rect.colliderect(power_rect):
                power_y = -5000
                power_x = random.randint(power_r, width - power_r)   
            
            # enemy 1
            e_y += e_s
            player_center_x = player_x + player_w // 2
            enemy_center_x = e_x

            if enemy_center_x < player_center_x:
                e_x += e_x_speed
            elif enemy_center_x > player_center_x:
                e_x -= e_x_speed   
            e_x = max(e_r, min(e_x, width - e_r))
            
            # enemy 2
            e2_y += E2_FALL_SPEED
            if ball_y > e2_y:
                if ball_x > e2_x:
                    e2_x += E2_FOLLOW_X_SPEED
                elif ball_x < e2_x:
                    e2_x -= E2_FOLLOW_X_SPEED
             
            e_x = max(e_r, min(width - e_r, e_x))
            e_y = max(e_r, min(height - e_r, e_y))

            e2_x = max(e2_r, min(width - e2_r, e2_x))
            e2_y = max(e2_r, min(height - e2_r, e2_y))
            
            if border_rect.colliderect(e_rect):
                e_y = -e_r * 2
                e_x = random.randint(e_r,width - e_r)
            
            if border_rect.colliderect(e2_rect):
                e2_y = -e_r * 2
                e2_x = random.randint(e2_r,width - e2_r)
            
            if border_rect.colliderect(e3_rect):
                e3_y = -e3_r * 2
                e3_x = random.randint(e3_r,width - e3_r)
            
            if score >= 100 and not level_finished:
                level_finished = True
                unlock_next_level(
                current_level_num)
                game_state = "ending"
            
            if lives == 0:
                game_state = "ending"
                  
            if p_a:
                color = (50,150,255, 100)
        
            elif power_active:
                color = (0,200,0, 100) 
        
            else:
                 color = (255,255,0, 100) 
            
            win.fill(white)
            win.blit(bg_img, (0, bg_y1))
            win.blit(bg_img, (0, bg_y2))
            win.blit(border_img, (0, b_y+100)) 
            current_bar_y=POWER_BAR_Y
            pygame.draw.rect(win, (200,200,200), level_pause)
            pause_txt = font.render("| |", True, black)
            win.blit(pause_txt, (level_pause.x+1.5 , level_pause.y))
           
            player_trail.append((player_x, player_y)) 
            if len(player_trail) > MAX_TRAIL:
                player_trail.pop(0) 
            for i, pos in enumerate(player_trail):
                alpha = int(255 * (i / MAX_TRAIL))
                trail_surf = pygame.Surface((player_w, player_h), pygame.SRCALPHA)
                trail_surf.fill(color)  
                win.blit(trail_surf, pos)   
            
            draw_damage_popups(win, damage_popups, font_small)     
                                     
            if p_a:
                win.blit(blue_img, (player_x, player_y))
            elif power_active:
                win.blit(green_img, (player_x, player_y))
            else:
                win.blit(slide_img, (player_x, player_y))                 
                    
            if power_active:
                win.blit(font.render("INVINCIBLE", True, (0,200,0)),
             (POWER_BAR_X , current_bar_y - 38))
             
            if power_active:
                remaining = max(0, power_end_time - pygame.time.get_ticks())

                progress = remaining / power_duration
                progress = max(0, min(1, progress))

                bar_width = int(POWER_BAR_W * progress)

                pygame.draw.rect(
            win, (180, 180, 180),
        (POWER_BAR_X, current_bar_y, POWER_BAR_W, POWER_BAR_H)
    )

                pygame.draw.rect(
        win, (0, 220, 0),
        (POWER_BAR_X, current_bar_y, bar_width, POWER_BAR_H)
    )
    
                current_bar_y += POWER_BAR_H + 10

                if remaining <= 0:
                    power_active = False
                
        if p_a:
            win.blit(font.render("2 × score", True, blue),
             (POWER_BAR_X , POWER_BAR_Y+80))
    
        if p_a:
            remaining = max(0, p_end_time - pygame.time.get_ticks())

            progress = remaining / power2_duration
            
            progress = max(0, min(1, progress))

            bar_width = int(POWER_BAR_W * progress)

            pygame.draw.rect(
        win, (180, 180, 180),
        (POWER_BAR_X, current_bar_y+20, POWER_BAR_W, POWER_BAR_H)
    )

            pygame.draw.rect(
        win, (50, 150, 255),  
        (POWER_BAR_X, current_bar_y+20, bar_width, POWER_BAR_H)
    )

            if remaining <= 0:
                p_a = False
            
        if power_active:
            cx = player_x + player_w // 2
            cy = player_y + player_h // 2            
            draw_glow(win, (cx, cy), 100, (0, 120, 255), 80)
                        
        for i in range(lives):
             win.blit(heart_img, (width - (i + 1) * 45 - 20, 20))
      
        for p in particles[:]:
            p.update()
            p.draw(win)
            if p.life <= 0:
                particles.remove(p)
                
        target_text = font.render(f"Target: 100",True,black)
        win.blit(target_text,(width-230,70))
        
        win.blit(power_img, (power_x - 20, power_y - 20))
        
        win.blit(power2_img, (p_x - 20, p_y - 20))     
        win.blit(ball_img, (ball_x - 25, ball_y - 25))
        
        win.blit(enemy4_img, (e_x - 25, e_y - 25)) 
        
        win.blit(enemy3_img, e2_rect) 
        
        win.blit(enemy2_img, e3_rect) 
  
        score_text = font.render(f"score: {score}", True, black)
        win.blit(score_text, (30,30))
        pygame.display.update()
        clock.tick(FPS)
        continue
    
    if game_state == "level 4":
        current_level_name = "level 4"
        current_level_num = 4
        if not paused:
            ball_s = 18
            s_limit = 21
            bg_y1 += bg_speed
            bg_y2 += bg_speed
            if bg_y1 >= height:
                bg_y1 = -height
            
            if bg_y2 >= height:
                bg_y2 = -height
            ball_y += ball_s
            
            power_y += power_speed
            p_y += p_s           
           
            if player_rect.colliderect(ball_rect):
                for _ in range(12):
                    particles.append(
            Particle(ball_x, ball_y, (255, 80, 80)))
                if not p_a:
                    score += 1
                    spawn_damage_popup(
                    damage_popups,
                    "+ 1",
                    200,
                    20,
                    (255, 80, 80)) 
                    coins += 1
                    ball_y = -ball_r
                    ball_x = random.randint(ball_r,width - ball_r)
                    if ball_s >= s_limit:
                        ball_s = 21
                        catch_sound.play()
                    if ball_s <= s_limit:
                        ball_s += 0.2    
                        catch_sound.play()
                 
                if  p_a:
                    score += 2
                    spawn_damage_popup(
                    damage_popups,
                    "+ 2",
                    200,
                    20,
                    (255, 80, 80))
                    coins += 2
                    ball_y = -ball_r
                    ball_x = random.randint(ball_r,width - ball_r)
                    if ball_s >= s_limit:
                        ball_s = 21
                        power2_sound.play()
                    if ball_s <= s_limit:
                        ball_s += 0.2   
                        power2_sound.play()
            
            if player_rect.colliderect(power_rect):
                for _ in range(15):
                    particles.append(
        Particle(power_x, power_y, (0, 200, 0))
    )
                power_duration = 4000   
                power_end_time = pygame.time.get_ticks() + power_duration
                power_active = True
                power_y = -5000
                power_x = random.randint(power_r, width - power_r)
                if not power1_sound_playing:
                    power1_sound.play()
                    pygame.time.set_timer(POWER1_SOUND_STOP, 4000)
                    power1_sound_playing = True
                    
            if ball_rect.colliderect(e_rect):
                for _ in range(15):
                    particles.append(
        Particle(e_x, e_y, red)
    )
                ball_y = -ball_r
                ball_x = random.randint(ball_r,width - ball_r)
            
            if ball_rect.colliderect(e2_rect):
                for _ in range(15):
                    particles.append(
        Particle(e2_x, e2_y, red)
    )
                ball_y = -ball_r
                ball_x = random.randint(ball_r,width - ball_r)
                 
            if player_rect.colliderect(p_rect):
                for _ in range(15):
                    particles.append(
            Particle(p_x, p_y, (50, 150, 255))
    )   
                powe_sound.play()
                p_a = True
                power2_duration = 4000
                p_end_time = pygame.time.       get_ticks() + POWER_TIME
                p_y = -3000
                p_x = random.randint(p_r, width - p_r)
                
            if power_active and pygame.time.get_ticks() > power_end_time:
                power_active = False
        
            if p_a and pygame.time.get_ticks() > p_end_time:
                p_a = False
        
            if player_rect.colliderect(e_rect):
                if power_active:
                    e_y = -e_r * 1.5
                    e_x = random.randint(e_r, width - e_r)
                if not power_active:
                    e_y = -e_r * 1.5
                    live_minus.play()
                    lives -= 1
           
            if player_rect.colliderect(e2_rect):
                if power_active:
                    e2_y = -e2_r * 1.5
                    e2_x = random.randint(e2_r, width - e2_r)
                if not power_active:
                    e2_y = -e2_r * 1.5
                    live_minus.play()
                    lives -= 1
                             
            if border_rect.colliderect(p_rect):
                p_y = -3000
                p_x = random.randint(p_r, width - p_r)                                             
            if border_rect.colliderect(ball_rect):
                if power_active:
                    ball_y = -ball_r
                    ball_x = random.randint(ball_r, width - ball_r)
                    if ball_s >= s_limit:
                        ball_s = 21
                    if ball_s <= s_limit:
                        ball_s += 0.2   
                
                if not power_active:
                    lives -= 1
                    ball_y = -ball_r
                    ball_x = random.randint(ball_r, width - ball_r)
                    live_minus.play()
                    if ball_s >= s_limit:
                        ball_s = 21
                    if ball_s <= s_limit:
                        ball_s += 0.2   
                
            if border_rect.colliderect(power_rect):
                power_y = -5000
                power_x = random.randint(power_r, width - power_r)   
            
            # enemy 1
            e_y += e_s
            player_center_x = player_x + player_w // 2
            enemy_center_x = e_x

            if enemy_center_x < player_center_x:
                e_x += e_x_speed
            elif enemy_center_x > player_center_x:
                e_x -= e_x_speed   
            e_x = max(e_r, min(e_x, width - e_r))
            
            # enemy 2
            e2_y += E2_FALL_SPEED
            if ball_y > e2_y:
                if ball_x > e2_x:
                    e2_x += E2_FOLLOW_X_SPEED
                elif ball_x < e2_x:
                    e2_x -= E2_FOLLOW_X_SPEED
            
            e_x = max(e_r, min(width - e_r, e_x))
            e_y = max(e_r, min(height - e_r, e_y))

            e2_x = max(e2_r, min(width - e2_r, e2_x))
            e2_y = max(e2_r, min(height - e2_r, e2_y))

            if border_rect.colliderect(e_rect):
                e_y = -e_r * 2
                e_x = random.randint(e_r,width - e_r)
                
            if border_rect.colliderect(e2_rect):
                e2_y = -e_r * 2
                e2_x = random.randint(e2_r,width - e2_r)
            
            if score >= 100 and not level_finished:
                level_finished = True
                unlock_next_level(
                current_level_num)
                game_state = "ending"
            
            if lives == 0:
                game_state = "ending"
                  
            if p_a:
                color = (50,150,255, 100)
        
            elif power_active:
                color = (0,200,0, 100) 
        
            else:
                 color = (255,255,0, 100) 
            
            win.fill(white)
            win.blit(bg_img, (0, bg_y1))
            win.blit(bg_img, (0, bg_y2))
            win.blit(border_img, (0, b_y+100)) 
            current_bar_y=POWER_BAR_Y
            pygame.draw.rect(win, (200,200,200), level_pause)
            pause_txt = font.render("| |", True, black)
            win.blit(pause_txt, (level_pause.x+1.5 , level_pause.y))
            
            player_trail.append((player_x, player_y)) 
            if len(player_trail) > MAX_TRAIL:
                player_trail.pop(0)
            for i, pos in enumerate(player_trail):
                alpha = int(255 * (i / MAX_TRAIL))
                trail_surf = pygame.Surface((player_w, player_h), pygame.SRCALPHA)
                trail_surf.fill(color)  
                win.blit(trail_surf, pos)   
            
            draw_damage_popups(win, damage_popups, font_small) 
            if p_a:
                win.blit(blue_img, (player_x, player_y))
            elif power_active:
                win.blit(green_img, (player_x, player_y))
            else:
                win.blit(slide_img, (player_x, player_y))
               
                    
            if power_active:
                win.blit(font.render("INVINCIBLE", True, (0,200,0)),
             (POWER_BAR_X , current_bar_y - 38))
             
            if power_active:
                remaining = max(0, power_end_time - pygame.time.get_ticks())

                progress = remaining / power_duration
                progress = max(0, min(1, progress))

                bar_width = int(POWER_BAR_W * progress)

                pygame.draw.rect(
            win, (180, 180, 180),
        (POWER_BAR_X, current_bar_y, POWER_BAR_W, POWER_BAR_H)
    )

                pygame.draw.rect(
        win, (0, 220, 0),
        (POWER_BAR_X, current_bar_y, bar_width, POWER_BAR_H)
    )
    
                current_bar_y += POWER_BAR_H + 10

                if remaining <= 0:
                    power_active = False
                
        if p_a:
            win.blit(font.render("2 × score", True, blue),
             (POWER_BAR_X , POWER_BAR_Y+80))
    
        if p_a:
            remaining = max(0, p_end_time - pygame.time.get_ticks())

            progress = remaining / power2_duration
            
            progress = max(0, min(1, progress))

            bar_width = int(POWER_BAR_W * progress)

            pygame.draw.rect(
        win, (180, 180, 180),
        (POWER_BAR_X, current_bar_y+20, POWER_BAR_W, POWER_BAR_H)
    )

            pygame.draw.rect(
        win, (50, 150, 255),  
        (POWER_BAR_X, current_bar_y+20, bar_width, POWER_BAR_H)
    )

            if remaining <= 0:
                p_a = False
            
        if power_active:
            cx = player_x + player_w // 2
            cy = player_y + player_h // 2            
            draw_glow(win, (cx, cy), 100, (0, 120, 255), 80)
                        
        for i in range(lives):
             win.blit(heart_img, (width - (i + 1) * 45 - 20, 20))
      
        for p in particles[:]:
            p.update()
            p.draw(win)
            if p.life <= 0:
                particles.remove(p)
                
        target_text = font.render(f"Target: 100",True,black)
        win.blit(target_text,(width-230,70))
        
        win.blit(power_img, (power_x - 20, power_y - 20))
        
        win.blit(power2_img, (p_x - 20, p_y - 20))     
        win.blit(ball_img, (ball_x - 25, ball_y - 25))
        
        win.blit(enemy4_img, (e_x - 25, e_y - 25)) 
        
        win.blit(enemy3_img, e2_rect) 
  
        score_text = font.render(f"score: {score}", True, black)
        win.blit(score_text, (30,30))
        pygame.display.update()
        clock.tick(FPS)
        continue
    
    if game_state == "level 6":
        current_level_name = "level 6"
        current_level_num = 6
        if not paused:
            ball_s = 18
            s_limit = 21
            bg_x -= bg_speed
            if bg_x <= -bg_width:
                bg_x = 0
            bg_y1 += bg_speed
            bg_y2 += bg_speed
            if bg_y1 >= height:
                bg_y1 = -height
            
            if bg_y2 >= height:
                bg_y2 = -height
                
            if not boss_active:
                ball_y += ball_s
           
            if boss_state == "idle":
                boss_img = boss1_img
            elif boss_state == "attack":
                if boss_shield_flash:
                    boss_img = boss5_img
                elif not boss_shield:
                    boss_img = boss1_img
                else:
                    boss_img = boss2_img
            
            damage = update_draw_blasts(win, blasts, player_rect)
            if damage > 0:
                player_hp -= damage
                spawn_damage_popup(
                damage_popups, 
                f"-{damage}",
                player_rect.centerx,
                player_rect.top,
                (255, 80, 80))
    
            update_shield_energy(
            boss_shield)
            if boss_shield_flash:
                if pygame.time.get_ticks() - boss_shield_flash_start >= BOSS_SHIELD_FLASH_TIME:
                    boss_shield_flash = False
            
            if boss_hp <= 100 and boss_hp >= 61:
                enemy_pic = enemy_img
                
            elif boss_hp <= 60 and boss_hp >= 31:
                enemy_pic = enemy2_img
                
            if not boss_active:
                power_y += power_speed
                p_y += p_s   
            
            if boss_hp <= 60 and boss_hp >= 30:
                boss_attack = 2
                    
            if score >= 10 and not enemy3_active and not boss_active:
                enemy3_active = True
                e3_y = -e3_r * 2
                e3_x = random.randint(e3_r, width - e3_r)
        
            if enemy3_active and (not boss_active or boss_attack == 2):
                e3_y += e3_speed
                e3_x += e3_x_speed

                if e3_x <= 0 or e3_x >= width - e3_r:
                    e3_x_speed *= -1

                if e3_y > height:
                    e3_y = -e3_r * 2
                    e3_x = random.randint(e3_r, width - e3_r)
            if boss_attack_side == "right" and attack_rect.colliderect(e_rect):
                e_y = - e_r*2
                boss_attack_side = "left"
                
            if boss_attack_side == "left" and attack_rect.colliderect(e_rect):
                e_y = - e_r*2
                boss_attack_side = "right"
            
            now = pygame.time.get_ticks()
            cycle_time = BOSS_SHIELD_ON_TIME + BOSS_SHIELD_OFF_TIME
            elapsed = (now - boss_shield_cycle_start) % cycle_time
            if elapsed < BOSS_SHIELD_ON_TIME:
                boss_shield = True
            else:
                boss_shield = False
                gap_elapsed = elapsed - BOSS_SHIELD_ON_TIME
    
            if boss_attack == 1:
                for i, rect in enumerate(boss_enemy_rects):
                    rect.y += 6
                
            if boss_attack == 2:
                for i, rect in enumerate(boss_enemy_rects):
                    # movement
                    rect.y += 6
                    rect.x += 4 * boss_enemy_dirs[i]

                    # screen bounds
                    if rect.left <= 0:
                        rect.left = 0
                        boss_enemy_dirs[i] = 1

                    elif rect.right >= width:
                        rect.right = width
                        boss_enemy_dirs[i] = -1

                    # safe zone reflection
                    if safe_zone and rect.colliderect(safe_zone_rect):
                        if boss_enemy_dirs[i] > 0:
                            rect.right = safe_zone_rect.left
                        else:
                            rect.left = safe_zone_rect.right
                        boss_enemy_dirs[i] *= -1
        
            if player_rect.colliderect(ball_rect):
                for _ in range(12):
                    particles.append(
            Particle(ball_x, ball_y, (255, 80, 80)))
                if not p_a:
                    score += 1
                    spawn_damage_popup(
                    damage_popups,
                    "+ 1",
                    200,
                    20,
                    (255, 80, 80))
                    ammo += 1
                    coins += 1
                    ball_y = -ball_r
                    ball_x = random.randint(ball_r,width - ball_r)
                    if ball_s >= s_limit:
                        ball_s = 21
                        catch_sound.play()
                    if ball_s <= s_limit:
                        ball_s += 0.2    
                        catch_sound.play()
                 
                if  p_a:
                    score += 2
                    spawn_damage_popup(
                    damage_popups,
                    "+ 2",
                    200,
                    20,
                    (255, 80, 80))
                    ammo += 2
                    coins += 2
                    ball_y = -ball_r
                    ball_x = random.randint(ball_r,width - ball_r)
                    if ball_s >= s_limit:
                        ball_s = 21
                        power2_sound.play()
                    if ball_s <= s_limit:
                        ball_s += 0.2   
                        power2_sound.play()
            
            if player_rect.colliderect(power_rect):
                for _ in range(15):
                    particles.append(
        Particle(power_x, power_y, (0, 200, 0))
    )
                power_duration = 4000   
                power_end_time = pygame.time.get_ticks() + power_duration
                power_active = True
                power_y = -5000
                power_x = random.randint(power_r, width - power_r)
                if not power1_sound_playing:
                    power1_sound.play()
                    pygame.time.set_timer(POWER1_SOUND_STOP, 4000)
                    power1_sound_playing = True
                    
            if ball_rect.colliderect(e_rect):
                for _ in range(15):
                    particles.append(
        Particle(e_x, e_y, red))
                ball_y = -ball_r
                ball_x = random.randint(ball_r,width - ball_r)
            
            if boss_active and update_mine_drones(player_rect):
                if not power_active:
                    player_hp -= 8
                    blast_sound.play()
        
            if boss_active and update_drones(player_rect):
                if not power_active:
                    player_hp -= 5
                    live_minus.play()
          
            if boss_active and update_missiles(player_rect):
                if not power_active:
                    player_hp -= 7
        
            for rect in boss_enemy_rects[:]:
                if rect.colliderect(border_rect):
                    for _ in range(6):
                        particles.append(Particle(rect.centerx, rect.bottom, red))
                    boss_enemy_rects.remove(rect)
            if boss_state == "attack" and len(boss_enemy_rects) == 0 and not boss_waiting_next_wave:
                boss_waiting_next_wave = True
                boss_wave_clear_time = pygame.time.get_ticks()
        
            if ball_rect.colliderect(e2_rect):
                for _ in range(15):
                    particles.append(
        Particle(e2_x, e2_y, red)
    )
                ball_y = -ball_r
                ball_x = random.randint(ball_r,width - ball_r)
                
            if ball_rect.colliderect(e3_rect):
                for _ in range(15):
                    particles.append(
        Particle(e3_x, e3_y, red)
    )
                ball_y = -ball_r
                ball_x = random.randint(ball_r,width - ball_r)
                   
            if player_rect.colliderect(p_rect):
                for _ in range(15):
                    particles.append(
            Particle(p_x, p_y, (50, 150, 255))
    )   
                powe_sound.play()
                p_a = True
                power2_duration = 4000
                p_end_time = pygame.time.       get_ticks() + POWER_TIME
                p_y = -3000
                p_x = random.randint(p_r, width - p_r)
                
            if power_active and pygame.time.get_ticks() > power_end_time:
                power_active = False
        
            if p_a and pygame.time.get_ticks() > p_end_time:
                p_a = False
        
            if player_rect.colliderect(e_rect):
                if power_active:
                    e_y = -e_r * 1.5
                    e_x = random.randint(e_r, width - e_r)
                if not boss_active and not power_active:
                    e_y = -e_r * 1.5
                    live_minus.play()
                    lives -= 1
           
            if player_rect.colliderect(e2_rect):
                if power_active:
                    e2_y = -e2_r * 1.5
                    e2_x = random.randint(e2_r, width - e2_r)
                if not boss_active and not power_active:
                    e2_y = -e2_r * 1.5
                    live_minus.play()
                    lives -= 1
             
            if score >= 50 and not boss_active:
                pygame.mixer.music.stop()
                boss_intro.play()
                boss_active = True
                boss_y = -300 
                boss_state = "idle"
                boss_spawn_time = pygame.time.get_ticks()
                boss_fight_start_time = pygame.time.get_ticks()
                ball_y = -ball_r
                e_y = -e_r * 2
                e2_y = -e2_r * 2
                e3_y = -e3_r * 2
                enemy2_active = False
                enemy3_active = False
                
            BOSS_ENTRY_SPEED = 4
            BOSS_TARGET_Y = 70
            
            if boss_active and boss_state == "idle":
                if boss_y < BOSS_TARGET_Y:
                    boss_y += BOSS_ENTRY_SPEED
                else:
                    boss_y = BOSS_TARGET_Y
                    boss_state = "attack" 
                
            now = pygame.time.get_ticks()   
            
            boss_rect = pygame.Rect(boss_x, boss_y, 300, 300)
            if boss_active and boss_state == "attack":
                try_surprise_attack()            
                                            
            if boss_active and boss_state == "attack" and boss_waiting_next_wave:
                if not safe_zone and now - safe_zone_cooldown >= SAFE_ZONE_RESPAWN_TIME:
                    safe_zone_x = random.randint(0, width - SAFE_ZONE_W)
                    safe_zone_y = player_y + player_h // 2 - SAFE_ZONE_H // 2
                    safe_zone_rect.topleft = (safe_zone_x, safe_zone_y)
                    safe_zone = True
                    safe_zone_spawn_time = now
                if safe_zone and now - safe_zone_spawn_time >= SAFE_ZONE_VISIBLE_TIME:
                    safe_zone = False
                    safe_zone_cooldown = now
                
                if boss_state == "attack" and len(boss_enemy_rects) == 0 and not boss_waiting_next_wave:
                    boss_waiting_next_wave = True
                    boss_wave_clear_time = now
                    
                if boss_state == "attack" and boss_waiting_next_wave:
                    if now - boss_wave_clear_time >= BOSS_WAVE_DELAY:
                        new_enemies = spawn_boss_enemies(boss_x, boss_y, boss_w)
                        boss_enemy_rects = new_enemies
                        boss_enemy_dirs = [random.choice([-1, 1]) for _ in new_enemies]
                        boss_waiting_next_wave = False
            
            current_time = pygame.time.get_ticks()
            if boss_active and boss_state == "attack" and boss_hp <= 30:
                if laser_active and not laser2_active:
                    if current_time - laser_start_time >= LASER2_DELAY:
                        spawn_boss_laser2()
                if laser2_active and boss_laser2:
                    if laser2_falling:
                        boss_laser2.height += LASER_SPEED
                        if boss_laser2.colliderect(border_rect):
                            boss_laser2.height = border_rect.y
                            laser2_falling = False

                    if current_time - laser2_start_time >= LASER_ACTIVE_TIME:
                        laser2_active = False
                        boss_laser2 = None
        
            if boss_active and boss_state == "attack" and boss_hp <= 60:
                if laser_active and boss_laser:
                    if laser_falling:
                        laser_sound.play()
                        boss_laser.height += LASER_SPEED
                        if boss_laser.colliderect(border_rect):
                            boss_laser.height = border_rect.y
                            laser_falling = False
                            shake_time = pygame.time.get_ticks() 
                    if current_time - laser_start_time >= LASER_ACTIVE_TIME:
                        laser_active = False
                        boss_laser = None
                        laser_cooldown_time = current_time

                else:
                    if current_time - laser_cooldown_time >= LASER_COOLDOWN:
                        spawn_boss_laser()
            
            if laser_active and boss_laser:
                if player_rect.colliderect(boss_laser):
                    if not power_active:
                        player_hp -= 4
                        live_minus.play()
            
            for i in range(len(boss_enemy_rects) - 1, -1, -1):
                if boss_enemy_rects[i].top > height:
                    boss_enemy_rects.pop(i)
                    boss_enemy_dirs.pop(i)
                    
            if laser2_active and boss_laser2:
                if player_rect.colliderect(boss_laser2):
                    if not power_active:
                        player_hp -= 4
                        live_minus.play()
        
            for i, rect in enumerate(boss_enemy_rects[:]):
                if rect.colliderect(player_rect):
                    player_hp -= 4
                    boss_enemy_rects.remove(rect)
                elif safe_zone and rect.colliderect(safe_zone_rect):
                    boss_enemy_dirs[i] *= -1
                    rect.x += boss_enemy_dirs[i] * 30
                    
            if not boss_state == "attack":
                boss_timer_started = False
                time_text = "00:00"
    
            if boss_state == "attack" and not boss_timer_started:
                boss_fight_start_time = pygame.time.get_ticks()
                boss_timer_started = True
                    
            if boss_state == "attack":
                now = pygame.time.get_ticks()
                boss_fight_time_ms = now - boss_fight_start_time
                total_seconds = boss_fight_time_ms // 1000
                minutes = total_seconds // 60
                seconds = total_seconds % 60

                time_text = f"{minutes:02d}:{seconds:02d}"
    
            for bullet in bullets[:]:
                for rect in boss_enemy_rects[:]:
                    if bullet.colliderect(rect):
                        bullets.remove(bullet)
                        boss_enemy_rects.remove(rect)
                        break                 
                                 
            for bullet in bullets[:]:
                if bullet.colliderect(boss_rect):
                    bullets.remove(bullet)
                    if  boss_shield:            
                        boss_shield_flash = True
                        boss_shield_flash_start = pygame.time.get_ticks()
                    else:
                        boss_hp -= 3
                        spawn_damage_popup(
        damage_popups,
        "-3",
        boss_rect.centerx + 200,
        boss_y - 30,
        (255, 80, 80))
            
            if boss_shield_flash:
                if pygame.time.get_ticks() - boss_shield_flash_start >= BOSS_SHIELD_FLASH_TIME:
                    boss_shield_flash = False
        
            if player_rect.colliderect(e3_rect):
                if power_active:
                    e3_y = -e3_r * 1.5
                    e3_x = random.randint(e3_r, width - e3_r)
                if not power_active:
                    e3_y = -e3_r * 1.5
                    live_minus.play()
                    lives -= 1
    
            if border_rect.colliderect(p_rect):
                p_y = -3000
                p_x = random.randint(p_r, width - p_r)                                             
            if border_rect.colliderect(ball_rect):
                if power_active:
                    ball_y = -ball_r
                    ball_x = random.randint(ball_r, width - ball_r)
                    if ball_s >= s_limit:
                        ball_s = 21
                    if ball_s <= s_limit:
                        ball_s += 0.2   
                
                if not power_active:
                    lives -= 1
                    ball_y = -ball_r
                    ball_x = random.randint(ball_r, width - ball_r)
                    live_minus.play()
                    if ball_s >= s_limit:
                        ball_s = 21
                    if ball_s <= s_limit:
                        ball_s += 0.2 
    
            if border_rect.colliderect(power_rect):
                power_y = -5000
                power_x = random.randint(power_r, width - power_r)   
            
            # enemy 1
            if not boss_active:
                e_y += e_s
                player_center_x = player_x + player_w // 2
                enemy_center_x = e_x
                if enemy_center_x < player_center_x:
                    e_x += e_x_speed
                elif enemy_center_x > player_center_x:
                    e_x -= e_x_speed   
                e_x = max(e_r, min(e_x, width - e_r))
            
            # enemy 2
            if not boss_active:
                e2_y += E2_FALL_SPEED
                if ball_y > e2_y:
                    if ball_x > e2_x:
                        e2_x += E2_FOLLOW_X_SPEED
                    elif ball_x < e2_x:
                        e2_x -= E2_FOLLOW_X_SPEED
             
            e_x = max(e_r, min(width - e_r, e_x))
            e_y = max(e_r, min(height - e_r, e_y))

            e2_x = max(e2_r, min(width - e2_r, e2_x))
            e2_y = max(e2_r, min(height - e2_r, e2_y))
            
            if border_rect.colliderect(e_rect):
                e_y = -e_r * 2
                e_x = random.randint(e_r,width - e_r)
                
            if border_rect.colliderect(e2_rect):
                e2_y = -e_r * 2
                e2_x = random.randint(e2_r,width - e2_r)
            
            if border_rect.colliderect(e3_rect):
                e3_y = -e3_r * 2
                e3_x = random.randint(e3_r,width - e3_r) 
            
            if boss_hp <= 0 and not level_finished:
                level_finished = True
                unlock_next_level(
                current_level_num)
                boss_defeated = True
                game_state = "ending"
            
            if player_hp <= 0:
                game_state = "ending"
                
            if current_level_num == 6:
                level_completed = boss_defeated
            else:
                target = LEVEL_TARGETS[current_level_num]
                
            if lives <= 0:
                lives = 0
                game_state = "ending"
                  
            if p_a:
                color = (50,150,255, 100)
        
            elif power_active:
                color = (0,200,0, 100) 
        
            else:
                 color = (255,255,0, 100) 
            
            if boss_state == "attack" and not button_active:
                button_active = True
                
            if boss_active: 
                win.fill(black)                  
                win.blit(bg_dark_img, (bg_x, 0))
                win.blit(bg_dark_img, (bg_x + bg_width, 0))
                
                win.blit(boss_img, boss_rect)
                
                draw_player_hp_bar(
    win,
    player_hp,
    MAX_PLAYER_LIVES,
    PLAYER_HP_BAR_X,
    PLAYER_HP_BAR_Y,
    PLAYER_HP_BAR_W,                   
    PLAYER_HP_BAR_H)
                
                if safe_zone:
                    draw_safe_zone(win)
                    
                offset_x = 0
                offset_y = 0
                if pygame.time.get_ticks() - shake_time < SHAKE_DURATION:
                    offset_x = random.randint(-SHAKE_INTENSITY, SHAKE_INTENSITY)
                    offset_y = random.randint(-SHAKE_INTENSITY, SHAKE_INTENSITY)
    
                # Laser
                if laser_active and boss_laser:
                    laser_surf = pygame.Surface((boss_laser.width, boss_laser.height),pygame.SRCALPHA)
                    laser_surf.fill((255, 0, 0, 120))
                    win.blit(laser_surf, (boss_laser.x, boss_laser.y))
                    if not laser_falling:
                        impact_rect = pygame.Rect(boss_laser.x - 10,border_rect.y - 15,boss_laser.width + 20,15)
                        impact_surf = pygame.Surface((impact_rect.width, impact_rect.height),pygame.SRCALPHA)
                        impact_surf.fill((255, 80, 80, 180))
                        win.blit(impact_surf, (impact_rect.x, impact_rect.y))
                
                # Laser 2
                if laser2_active and boss_laser2:
                    laser2_surf = pygame.Surface((boss_laser2.width, boss_laser2.height), pygame.SRCALPHA)
                    laser2_surf.fill((255, 60, 60, 120))
                    win.blit(laser2_surf, (boss_laser2.x, boss_laser2.y))
                    if not laser2_falling:
                        impact_rect = pygame.Rect(boss_laser2.x - 10,border_rect.y - 15,boss_laser2.width + 20,15)
                        impact_surf = pygame.Surface((impact_rect.width, impact_rect.height),pygame.SRCALPHA)
                        impact_surf.fill((255, 60, 60, 180))
                        win.blit(impact_surf, (impact_rect.x, impact_rect.y))
                draw_damage_popups(win, damage_popups, font_small)
                if boss_active:
                    draw_mine_drones(win)  
           
                for drone in boss_drones:
                    win.blit(drone_img,drone["rect"])
                    
                for missile in boss_missiles:
                    win.blit(missile_img, missile["rect"])
    
                for bullet in bullets:
                    pygame.draw.circle(win, (255, 0, 0), bullet.center, 6)
                if button_active:
                    win.blit(attack_img, attack_button)
                
                update_surprise()
                win.blit(border_img, (0, b_y+100))
                timer_surf = font.render(time_text, True, (255, 255, 255))
                win.blit(timer_surf, (boss_x + 200, boss_y - 60))
                player_info = small_font.render("Player Info: ",True, white)
                health = small_font.render("health:",True, white)
                ammo_info = font.render(f"ammo: {ammo}",True, red)
                win.blit(player_info,(30,height - 230))
                win.blit(health,(50,height - 200))
                win.blit(ammo_info,(10,height - 140))
      
                draw_boss_bars(win)
                for rect in boss_enemy_rects:
                    win.blit(enemy_pic, rect)
                win.blit(slide_img, (player_x, player_y))
                
            else:
                win.fill(white) 
                win.blit(bg_img, (0, bg_y1))
                win.blit(bg_img, (0, bg_y2))
            win.blit(border_img, (0, b_y+100)) 
            current_bar_y=POWER_BAR_Y
            pygame.draw.rect(win, (200,200,200), level_pause)
            pause_txt = font.render("| |", True, black)
            win.blit(pause_txt, (level_pause.x+1.5 , level_pause.y))
            player_trail.append((player_x, player_y)) 
            if len(player_trail) > MAX_TRAIL:
                player_trail.pop(0)
            for i, pos in enumerate(player_trail):
                alpha = int(255 * (i / MAX_TRAIL))
                trail_surf = pygame.Surface((player_w, player_h), pygame.SRCALPHA)
                trail_surf.fill(color)  
                win.blit(trail_surf, pos)   
            
            if p_a:
                win.blit(blue_img, (player_x, player_y))
            elif power_active:
                win.blit(green_img, (player_x, player_y))
            else:
                win.blit(slide_img, (player_x, player_y))              
                    
            if power_active:
                win.blit(font.render("INVINCIBLE", True, (0,200,0)),
             (POWER_BAR_X , current_bar_y - 38))
             
            if power_active:
                remaining = max(0, power_end_time - pygame.time.get_ticks())

                progress = remaining / power_duration
                progress = max(0, min(1, progress))

                bar_width = int(POWER_BAR_W * progress)

                pygame.draw.rect(
            win, (180, 180, 180),
        (POWER_BAR_X, current_bar_y, POWER_BAR_W, POWER_BAR_H)
    )

                pygame.draw.rect(
        win, (0, 220, 0),
        (POWER_BAR_X, current_bar_y, bar_width, POWER_BAR_H)
    )
    
                current_bar_y += POWER_BAR_H + 10

                if remaining <= 0:
                    power_active = False
                
        if p_a:
            win.blit(font.render("2 × score", True, blue),
             (POWER_BAR_X , POWER_BAR_Y+80))
    
        if p_a:
            remaining = max(0, p_end_time - pygame.time.get_ticks())

            progress = remaining / power2_duration
            
            progress = max(0, min(1, progress))

            bar_width = int(POWER_BAR_W * progress)

            pygame.draw.rect(
        win, (180, 180, 180),
        (POWER_BAR_X, current_bar_y+20, POWER_BAR_W, POWER_BAR_H)
    )

            pygame.draw.rect(
        win, (50, 150, 255),  
        (POWER_BAR_X, current_bar_y+20, bar_width, POWER_BAR_H)
    )

            if remaining <= 0:
                p_a = False
    
        
        
        if power_active:
            cx = player_x + player_w // 2
            cy = player_y + player_h // 2            
            draw_glow(win, (cx, cy), 100, (0, 120, 255), 80)
       
        if not boss_active:    
            for i in range(lives):
                 win.blit(heart_img, (width - (i + 1) * 45 - 20, 20))
      
        for p in particles[:]:
            p.update()
            p.draw(win)
            if p.life <= 0:
                particles.remove(p)
          
        if not boss_active:      
            target_text = font.render(f"Target: Defeat boss",True,black)
            win.blit(target_text,(width-430,70))
        
        if not boss_active:
            win.blit(power_img, (power_x - 20, power_y - 20))
        
            win.blit(power2_img, (p_x - 20, p_y - 20))     
            win.blit(ball_img, (ball_x - 25, ball_y - 25))
        
            win.blit(enemy4_img, (e_x - 25, e_y - 25)) 
        
            win.blit(enemy3_img, e2_rect)
                     
        win.blit(enemy2_img, e3_rect)
        if not boss_active:   
            score_text = font.render(f"score: {score}", True, black)
            win.blit(score_text, (30,30))
        pygame.display.update()
        win.scroll(offset_x, offset_y)
        clock.tick(FPS)
        continue
    
    if game_state == "level 7":
        current_level_name = "level 7"
        current_level_num = 7
        if not paused:
            ball_s = 6
            s_limit = 9.8
            bg_y1 += bg_speed
            bg_y2 += bg_speed
            if bg_y1 >= height:
                bg_y1 = -height
            
            if bg_y2 >= height:
                bg_y2 = -height
            ball_y += ball_s
            
            power_y += power_speed
            p_y += p_s           
            
            if player_rect.colliderect(ball_rect):
                for _ in range(12):
                    particles.append(
            Particle(ball_x, ball_y, (255, 80, 80)))
                if not p_a:
                    score += 1
                    spawn_damage_popup(
                    damage_popups,
                    "+ 1",
                    200,
                    20,
                    (255, 80, 80))
                    coins += 1
                    ball_y = -ball_r
                    ball_x = random.randint(ball_r,width - ball_r)
                    if ball_s >= s_limit:
                        ball_s = 10
                        catch_sound.play()
                    if ball_s <= s_limit:
                        ball_s += 0.2    
                        catch_sound.play()
                 
                if  p_a:
                    score += 2
                    spawn_damage_popup(
                    damage_popups,
                    "+ 1",
                    200,
                    20,
                    (255, 80, 80))
                    coins += 2
                    ball_y = -ball_r
                    ball_x = random.randint(ball_r,width - ball_r)
                    if ball_s >= s_limit:
                        ball_s = 10
                        power2_sound.play()
                    if ball_s <= s_limit:
                        ball_s += 0.2   
                        power2_sound.play()
            
            for enemy in green_enemies:
                move_green_ball(enemy)
                enemy_rect = pygame.Rect(enemy["x"], enemy["y"], 55, 55)
                
                if enemy_rect.colliderect(player_rect):
                    if power_active:
                        reset_green_enemy(
                    enemy)
                    if not power_active:
                        lives -= 1
                        live_minus.play()
                        reset_green_enemy(
                        enemy)
                    continue
                
                if enemy_rect.colliderect(border_rect):
                    reset_green_enemy(
                    enemy)
                    continue
                
                if enemy_rect.colliderect(ball_rect):
                    ball_y = -ball_r
                    ball_x = random.randint(ball_r, width - ball_r)
                    continue
                      
            current_time = pygame.time.get_ticks()
            for enemy in green_enemies:
                seed = drop_seed(enemy, current_time)
                if seed:
                    seeds.append(seed)
        
            for seed in seeds[:]:
                state = update_seed(seed)
                if state == "destroy":
                    seeds.remove(seed)
        
            if player_rect.colliderect(power_rect):
                for _ in range(15):
                    particles.append(
        Particle(power_x, power_y, (0, 200, 0))
    )
                power_duration = 5000   
                power_end_time = pygame.time.get_ticks() + power_duration
                power_active = True
                power_y = -5000
                power_x = random.randint(power_r, width - power_r)
                if not power1_sound_playing:
                    power1_sound.play()
                    pygame.time.set_timer(POWER1_SOUND_STOP, 6000)
                    power1_sound_playing = True
                 
            if player_rect.colliderect(p_rect):
                for _ in range(15):
                    particles.append(
            Particle(p_x, p_y, (50, 150, 255))
    )   
                powe_sound.play()
                p_a = True
                power2_duration = POWER_TIME
                p_end_time = pygame.time.       get_ticks() + POWER_TIME
                p_y = -3000
                p_x = random.randint(p_r, width - p_r)
                
            if power_active and pygame.time.get_ticks() > power_end_time:
                power_active = False
        
            if p_a and pygame.time.get_ticks() > p_end_time:
                p_a = False
                    
            if border_rect.colliderect(p_rect):
                p_y = -3000
                p_x = random.randint(p_r, width - p_r)     
                                                        
            if border_rect.colliderect(ball_rect):
                if power_active:
                    ball_y = -ball_r
                    ball_x = random.randint(ball_r, width - ball_r)
                    if ball_s >= s_limit:
                        ball_s = 10
                    if ball_s <= s_limit:
                        ball_s += 0.2   
                
                if not power_active:
                    lives -= 1
                    ball_y = -ball_r
                    ball_x = random.randint(ball_r, width - ball_r)
                    live_minus.play()
                    if ball_s >= s_limit:
                        ball_s = 10
                    if ball_s <= s_limit:
                        ball_s += 0.2   
                
            if border_rect.colliderect(power_rect):
                power_y = -5000
                power_x = random.randint(power_r, width - power_r)   
              
            if score >= 15:
                e_y += e_s
            
            if score >= 20 and not level_finished:
                level_finished = True
                unlock_next_level(
                current_level_num)
                game_state = "ending"
            
            if lives == 0:
                game_state = "ending"
                  
            if p_a:
                color = (50,150,255, 100)
        
            elif power_active:
                color = (0,200,0, 100) 
        
            else:
                 color = (255,255,0, 100) 
            
            win.fill(white)
            win.blit(green_bg_img, (0, bg_y1))
            win.blit(green_bg_img, (0, bg_y2))
            win.blit(border_img, (0, b_y+100)) 
            current_bar_y=POWER_BAR_Y
            pygame.draw.rect(win, (200,200,200), level_pause)
            pause_txt = font.render("| |", True, black)
            win.blit(pause_txt, (level_pause.x+1.5 , level_pause.y))
            
            player_trail.append((player_x, player_y)) 
            if len(player_trail) > MAX_TRAIL:
                player_trail.pop(0)
            for i, pos in enumerate(player_trail):
                alpha = int(255 * (i / MAX_TRAIL))
                trail_surf = pygame.Surface((player_w, player_h), pygame.SRCALPHA)
                trail_surf.fill(color)  
                win.blit(trail_surf, pos)   
            
            if p_a:
                win.blit(blue_img, (player_x, player_y))
            elif power_active:
                win.blit(green_img, (player_x, player_y))
            else:
                win.blit(slide_img, (player_x, player_y))
            
            draw_damage_popups(win, damage_popups, font_small) 
            x = width - 180
            y = height - 200
            if now < power2_ready_time:
                cooldown_img = power2use.copy()
                cooldown_img.fill((0, 0, 0, 180), special_flags=pygame.BLEND_RGBA_SUB)
                win.blit(cooldown_img, (x, y))

                progress = 1 - ((power2_ready_time - now) / POWER2_COOLDOWN)
                h = power2use.get_height()
                fill_h = int(h * progress)

                overlay = pygame.Surface(
        (power2use.get_width(), fill_h),
        pygame.SRCALPHA
    )
                overlay.fill((50, 150, 255, 120))  

                win.blit(
        overlay,
        (x, y + h - fill_h)
    )
            else:
                win.blit(power2use, (x, y))
    
            now = pygame.time.get_ticks()

            if now < power_ready_time:
                cooldown_img = power1use.copy()
                cooldown_img.fill((0, 0, 0, 180), special_flags=pygame.BLEND_RGBA_SUB)
                win.blit(cooldown_img, (20, height-200))

                progress = 1 - ((power_ready_time - now) / POWER_COOLDOWN)
                h = power1use.get_height()
                fill_h = int(h * progress)

                overlay = pygame.Surface(
        (power1use.get_width(), fill_h),
        pygame.SRCALPHA
    )
                overlay.fill((0, 255, 0, 120))

                win.blit(
        overlay,
        (20, height-200 + h - fill_h)
    )

            else:
                win.blit(power1use, (20, height-200))
                  
            if power_active:
                win.blit(font.render("INVINCIBLE", True, (0,200,0)),
             (POWER_BAR_X , current_bar_y - 38))
             
            if power_active:
                remaining = max(0, power_end_time - pygame.time.get_ticks())

                progress = remaining / power_duration
                progress = max(0, min(1, progress))

                bar_width = int(POWER_BAR_W * progress)

                pygame.draw.rect(
            win, (180, 180, 180),
        (POWER_BAR_X, current_bar_y, POWER_BAR_W, POWER_BAR_H)
    )

                pygame.draw.rect(
        win, (0, 220, 0),
        (POWER_BAR_X, current_bar_y, bar_width, POWER_BAR_H)
    )
    
                current_bar_y += POWER_BAR_H + 10

                if remaining <= 0:
                    power_active = False
                
        if p_a:
            win.blit(font.render("2 × score", True, blue),
             (POWER_BAR_X , POWER_BAR_Y+80))
    
        if p_a:
            remaining = max(0, p_end_time - pygame.time.get_ticks())

            progress = remaining / power2_duration
            
            progress = max(0, min(1, progress))

            bar_width = int(POWER_BAR_W * progress)

            pygame.draw.rect(
        win, (180, 180, 180),
        (POWER_BAR_X, current_bar_y+20, POWER_BAR_W, POWER_BAR_H)
    )

            pygame.draw.rect(
        win, (50, 150, 255),  
        (POWER_BAR_X, current_bar_y+20, bar_width, POWER_BAR_H)
    )

            if remaining <= 0:
                p_a = False
            
        if power_active:
            cx = player_x + player_w // 2
            cy = player_y + player_h // 2            
            draw_glow(win, (cx, cy), 100, (0, 120, 255), 80)
                        
        for i in range(lives):
             win.blit(heart_img, (width - (i + 1) * 45 - 20, 20))
      
        for p in particles[:]:
            p.update()
            p.draw(win)
            if p.life <= 0:
                particles.remove(p)
        
        target_text = font.render(f"Target: {20}",True,black)
        win.blit(target_text,(width-230,70))
        win.blit(power_img, (power_x - 20, power_y - 20))
        
        win.blit(power2_img, (p_x - 20, p_y - 20))     
        win.blit(ball_img, (ball_x - 25, ball_y - 25))
        
        for enemy in green_enemies:
            win.blit(green_enemy_img, (enemy["x"], enemy["y"]))

        for seed in seeds:
            win.blit(seed_img, (seed["x"], seed["y"]))
        
        if double > 9:
            available1_text = font.render("9+",True,black)
        if double <= 9:
            available1_text = font.render(f"{double}",True,black)
        if power1 > 9:
            available_text = font.render("9+",True,black)
        if power1 <= 9:
            available_text = font.render(f"{power1}",True,black)
            
        win.blit(available_text,(120,height-190))
        win.blit(available1_text,(width-80,height-190))
        score_text = font.render(f"score: {score}", True, black)
        win.blit(score_text, (30,30))
        pygame.display.update()
        clock.tick(FPS)
        continue
    
    if game_state == "level 8":
        current_level_name = "level 8"
        current_level_num = 8
        if not paused:
            ball_s = 12
            s_limit = 16
            bg_y1 += bg_speed
            bg_y2 += bg_speed
            if bg_y1 >= height:
                bg_y1 = -height
            
            if bg_y2 >= height:
                bg_y2 = -height
            ball_y += ball_s
            
            power_y += power_speed
            p_y += p_s           
    
            now = pygame.time.get_ticks()
            if slow_end_time and pygame.time.get_ticks() > slow_end_time:
                player_s = BASE_PLAYER_SPEED
                slow_end_time = 0
                
            if burst_enemy["active"]:
                move_burst_enemy(
                burst_enemy, player_rect)

                enemy_rect =  pygame.Rect(burst_enemy["x"], burst_enemy["y"], 55, 55)
    
                if enemy_rect.colliderect(player_rect):
                    burst_hit(burst_enemy)
                    burst_enemy["active"] = False
                    burst_respawn_time = now
                
                elif enemy_rect.colliderect(ball_rect):
                    ball_y = -ball_r
                    ball_x = random.randint(ball_r, width - ball_r)

                elif enemy_rect.colliderect(border_rect):
                    create_volcano_burst(
                    burst_enemy) 
                    reset_burst_enemy(
                    burst_enemy)
                    burst_enemy["active"] = False
                    burst_respawn_time = now

            else:
                if now - burst_respawn_time >= BURST_DELAY:
                    burst_enemy["x"] = random.randint(40, width - 40)
                    burst_enemy["y"] = -120
                    burst_enemy["active"] = True
    
            if player_rect.colliderect(ball_rect):
                for _ in range(12):
                    particles.append(
            Particle(ball_x, ball_y, (255, 80, 80)))
                if not p_a:
                    score += 1
                    spawn_damage_popup(
                    damage_popups,
                    "+ 1",
                    200,
                    20,
                    (255, 80, 80))
                    coins += 1
                    ball_y = -ball_r
                    ball_x = random.randint(ball_r,width - ball_r)
                    if ball_s >= s_limit:
                        ball_s = 12
                        catch_sound.play()
                    if ball_s <= s_limit:
                        ball_s += 0.2    
                        catch_sound.play()
                 
                if  p_a:
                    score += 2
                    spawn_damage_popup(
                    damage_popups,
                    "+ 2",
                    200,
                    20,
                    (255, 80, 80)) 
                    coins += 2
                    ball_y = -ball_r
                    ball_x = random.randint(ball_r,width - ball_r)
                    if ball_s >= s_limit:
                        ball_s = 12
                        power2_sound.play()
                    if ball_s <= s_limit:
                        ball_s += 0.2   
                        power2_sound.play()
            
            for enemy in green_enemies:
                move_green_ball(enemy)
                enemy_rect = pygame.Rect(enemy["x"], enemy["y"], 55, 55)
                
                if enemy_rect.colliderect(player_rect):
                    if power_active:
                        reset_green_enemy(
                    enemy)
                    if not power_active:
                        lives -= 1
                        live_minus.play()
                        reset_green_enemy(
                        enemy)
                    continue
                
                if enemy_rect.colliderect(border_rect):
                    reset_green_enemy(
                    enemy)
                    continue
                
                if enemy_rect.colliderect(ball_rect):
                    ball_y = -ball_r
                    ball_x = random.randint(ball_r, width - ball_r)
                    continue
                      
            current_time = pygame.time.get_ticks()
            for enemy in green_enemies:
                seed = drop_seed(enemy, current_time)
                if seed:
                    seeds.append(seed)
        
            for seed in seeds[:]:
                state = update_seed(seed)
                if state == "destroy":
                    seeds.remove(seed)
        
            if player_rect.colliderect(power_rect):
                for _ in range(15):
                    particles.append(
        Particle(power_x, power_y, (0, 200, 0))
    )
                power_duration = 5000   
                power_end_time = pygame.time.get_ticks() + power_duration
                power_active = True
                power_y = -5000
                power_x = random.randint(power_r, width - power_r)
                if not power1_sound_playing:
                    power1_sound.play()
                    pygame.time.set_timer(POWER1_SOUND_STOP, 6000)
                    power1_sound_playing = True
                 
            if player_rect.colliderect(p_rect):
                for _ in range(15):
                    particles.append(
            Particle(p_x, p_y, (50, 150, 255))
    )   
                powe_sound.play()
                p_a = True
                power2_duration = POWER_TIME
                p_end_time = pygame.time.       get_ticks() + POWER_TIME
                p_y = -3000
                p_x = random.randint(p_r, width - p_r)
                
            if power_active and pygame.time.get_ticks() > power_end_time:
                power_active = False
        
            if p_a and pygame.time.get_ticks() > p_end_time:
                p_a = False
                    
            if border_rect.colliderect(p_rect):
                p_y = -3000
                p_x = random.randint(p_r, width - p_r)     
                                                        
            if border_rect.colliderect(ball_rect):
                if power_active:
                    ball_y = -ball_r
                    ball_x = random.randint(ball_r, width - ball_r)
                    if ball_s >= s_limit:
                        ball_s = 12
                    if ball_s <= s_limit:
                        ball_s += 0.2   
                
                if not power_active:
                    lives -= 1
                    ball_y = -ball_r
                    ball_x = random.randint(ball_r, width - ball_r)
                    live_minus.play()
                    if ball_s >= s_limit:
                        ball_s = 12
                    if ball_s <= s_limit:
                        ball_s += 0.2   
                
            if border_rect.colliderect(power_rect):
                power_y = -5000
                power_x = random.randint(power_r, width - power_r)   
            
            if score >= 40 and not level_finished:
                level_finished = True
                unlock_next_level(
                current_level_num)
                game_state = "ending"
            
            if lives == 0:
                game_state = "ending"
                  
            if p_a:
                color = (50,150,255, 100)
        
            elif power_active:
                color = (0,200,0, 100) 
        
            else:
                 color = (255,255,0, 100) 
            
            update_volcano_bursts()
            win.fill(white)
            win.blit(green_bg_img, (0, bg_y1))
            win.blit(green_bg_img, (0, bg_y2))
            win.blit(border_img, (0, b_y+100)) 
            current_bar_y=POWER_BAR_Y
            pygame.draw.rect(win, (200,200,200), level_pause)
            pause_txt = font.render("| |", True, black)
            win.blit(pause_txt, (level_pause.x+1.5 , level_pause.y))
            
            player_trail.append((player_x, player_y)) 
            if len(player_trail) > MAX_TRAIL:
                player_trail.pop(0)
            for i, pos in enumerate(player_trail):
                alpha = int(255 * (i / MAX_TRAIL))
                trail_surf = pygame.Surface((player_w, player_h), pygame.SRCALPHA)
                trail_surf.fill(color)  
                win.blit(trail_surf, pos)   
            
            if p_a:
                win.blit(blue_img, (player_x, player_y))
            elif power_active:
                win.blit(green_img, (player_x, player_y))
            else:
                win.blit(slide_img, (player_x, player_y))
            
            draw_damage_popups(win, damage_popups, font_small) 
            x = width - 180
            y = height - 200
            if now < power2_ready_time:
                cooldown_img = power2use.copy()
                cooldown_img.fill((0, 0, 0, 180), special_flags=pygame.BLEND_RGBA_SUB)
                win.blit(cooldown_img, (x, y))

                progress = 1 - ((power2_ready_time - now) / POWER2_COOLDOWN)
                h = power2use.get_height()
                fill_h = int(h * progress)

                overlay = pygame.Surface(
        (power2use.get_width(), fill_h),
        pygame.SRCALPHA
    )
                overlay.fill((50, 150, 255, 120))  

                win.blit(
        overlay,
        (x, y + h - fill_h)
    )
            else:
                win.blit(power2use, (x, y))
    
            now = pygame.time.get_ticks()

            if now < power_ready_time:
                cooldown_img = power1use.copy()
                cooldown_img.fill((0, 0, 0, 180), special_flags=pygame.BLEND_RGBA_SUB)
                win.blit(cooldown_img, (20, height-200))

                progress = 1 - ((power_ready_time - now) / POWER_COOLDOWN)
                h = power1use.get_height()
                fill_h = int(h * progress)

                overlay = pygame.Surface(
        (power1use.get_width(), fill_h),
        pygame.SRCALPHA
    )
                overlay.fill((0, 255, 0, 120))

                win.blit(
        overlay,
        (20, height-200 + h - fill_h)
    )

            else:
                win.blit(power1use, (20, height-200))
                      
            if power_active:
                win.blit(font.render("INVINCIBLE", True, (0,200,0)),
             (POWER_BAR_X , current_bar_y - 38))
             
            if power_active:
                remaining = max(0, power_end_time - pygame.time.get_ticks())

                progress = remaining / power_duration
                progress = max(0, min(1, progress))

                bar_width = int(POWER_BAR_W * progress)

                pygame.draw.rect(
            win, (180, 180, 180),
        (POWER_BAR_X, current_bar_y, POWER_BAR_W, POWER_BAR_H)
    )

                pygame.draw.rect(
        win, (0, 220, 0),
        (POWER_BAR_X, current_bar_y, bar_width, POWER_BAR_H)
    )
    
                current_bar_y += POWER_BAR_H + 10

                if remaining <= 0:
                    power_active = False
                
        if p_a:
            win.blit(font.render("2 × score", True, blue),
             (POWER_BAR_X , POWER_BAR_Y+80))
    
        if p_a:
            remaining = max(0, p_end_time - pygame.time.get_ticks())

            progress = remaining / power2_duration
            
            progress = max(0, min(1, progress))

            bar_width = int(POWER_BAR_W * progress)

            pygame.draw.rect(
        win, (180, 180, 180),
        (POWER_BAR_X, current_bar_y+20, POWER_BAR_W, POWER_BAR_H)
    )

            pygame.draw.rect(
        win, (50, 150, 255),  
        (POWER_BAR_X, current_bar_y+20, bar_width, POWER_BAR_H)
    )

            if remaining <= 0:
                p_a = False
    
        
        
        if power_active:
            cx = player_x + player_w // 2
            cy = player_y + player_h // 2            
            draw_glow(win, (cx, cy), 100, (0, 120, 255), 80)
                        
        for i in range(lives):
             win.blit(heart_img, (width - (i + 1) * 45 - 20, 20))
      
        for p in particles[:]:
            p.update()
            p.draw(win)
            if p.life <= 0:
                particles.remove(p)
        
        target_text = font.render(f"Target: {40}",True,black)
        win.blit(target_text,(width-230,70))
        win.blit(power_img, (power_x - 20, power_y - 20))
        
        win.blit(power2_img, (p_x - 20, p_y - 20))     
        win.blit(ball_img, (ball_x - 25, ball_y - 25))
        
        if burst_enemy["active"]:
            win.blit(red_enemy_img, (burst_enemy["x"], burst_enemy["y"]))
            
        draw_volcano_bursts(win)
        
        for enemy in green_enemies:
            win.blit(green_enemy_img, (enemy["x"], enemy["y"]))

        for seed in seeds:
            win.blit(seed_img, (seed["x"], seed["y"]))
            
        if double > 9:
            available1_text = font.render("9+",True,black)
        if double <= 9:
            available1_text = font.render(f"{double}",True,black)
        if power1 > 9:
            available_text = font.render("9+",True,black)
        if power1 <= 9:
            available_text = font.render(f"{power1}",True,black)
            
        win.blit(available_text,(120,height-190))
        win.blit(available1_text,(width-80,height-190))
         
        score_text = font.render(f"score: {score}", True, black)
        win.blit(score_text, (30,30))
        pygame.display.update()
        clock.tick(FPS)
        continue
    
    if game_state == "level 9":
        current_level_name = "level 9"
        current_level_num = 9
        if not paused:
            ball_s = 15
            s_limit = 16
            bg_y1 += bg_speed
            bg_y2 += bg_speed
            if bg_y1 >= height:
                bg_y1 = -height
            
            if bg_y2 >= height:
                bg_y2 = -height
            ball_y += ball_s
            
            power_y += power_speed
            p_y += p_s           
    
            now = pygame.time.get_ticks()
            # movement
            shadow_ball_collision(
            shadow_enemy)
            if shadow_enemy["state"] == "single":
                shadow_enemy["y"] += 5

                if shadow_enemy["y"] > 200:
                    split_shadow_enemy(
        shadow_enemy)

            else:
                move_shadow_clones(
    shadow_enemy)

            shadow_collision(
shadow_enemy)
               
            if slow_end_time and pygame.time.get_ticks() > slow_end_time:
                player_s = BASE_PLAYER_SPEED
                slow_end_time = 0
                
            if burst_enemy["active"]:
                move_burst_enemy(
                burst_enemy, player_rect)

                enemy_rect = pygame.Rect(burst_enemy["x"], burst_enemy["y"], 55, 55)
    
                if enemy_rect.colliderect(player_rect):
                    burst_hit(burst_enemy)
                    burst_enemy["active"] = False
                    burst_respawn_time = now
                
                elif enemy_rect.colliderect(ball_rect):
                    ball_y = -ball_r
                    ball_x = random.randint(ball_r, width - ball_r)

                elif enemy_rect.colliderect(border_rect):
                    create_volcano_burst(
                    burst_enemy) 
                    reset_burst_enemy(
                    burst_enemy)
                    burst_enemy["active"] = False
                    burst_respawn_time = now

            else:
                if now - burst_respawn_time >= BURST_DELAY:
                    burst_enemy["x"] = random.randint(40, width - 40)
                    burst_enemy["y"] = -120
                    burst_enemy["active"] = True
    
            if player_rect.colliderect(ball_rect):
                for _ in range(12):
                    particles.append(
            Particle(ball_x, ball_y, (255, 80, 80)))
                if not p_a:
                    score += 1
                    spawn_damage_popup(
                    damage_popups,
                    "+ 1",
                    200,
                    20,
                    (255, 80, 80))
                    coins += 1
                    ball_y = -ball_r
                    ball_x = random.randint(ball_r,width - ball_r)
                    if ball_s >= s_limit:
                        ball_s = 15
                        catch_sound.play()
                    if ball_s <= s_limit:
                        ball_s += 0.2    
                        catch_sound.play()
                 
                if  p_a:
                    score += 2
                    spawn_damage_popup(
                    damage_popups,
                    "+ 2",
                    200,
                    20,
                    (255, 80, 80))
                    coins += 2
                    ball_y = -ball_r
                    ball_x = random.randint(ball_r,width - ball_r)
                    if ball_s >= s_limit:
                        ball_s = 15
                        power2_sound.play()
                    if ball_s <= s_limit:
                        ball_s += 0.2   
                        power2_sound.play()
            
            for enemy in green_enemies:
                move_green_ball(enemy)
                enemy_rect = pygame.Rect(enemy["x"], enemy["y"], 55, 55)
                
                if enemy_rect.colliderect(player_rect):
                    if power_active:
                        reset_green_enemy(
                    enemy)
                    if not power_active:
                        lives -= 1
                        live_minus.play()
                        reset_green_enemy(
                        enemy)
                    continue
                
                if enemy_rect.colliderect(border_rect):
                    reset_green_enemy(
                    enemy)
                    continue
                
                if enemy_rect.colliderect(ball_rect):
                    ball_y = -ball_r
                    ball_x = random.randint(ball_r, width - ball_r)
                    continue
                      
            current_time = pygame.time.get_ticks()
            for enemy in green_enemies:
                seed = drop_seed(enemy, current_time)
                if seed:
                    seeds.append(seed)
        
            for seed in seeds[:]:
                state = update_seed(seed)
                if state == "destroy":
                    seeds.remove(seed)
        
            if player_rect.colliderect(power_rect):
                for _ in range(15):
                    particles.append(
        Particle(power_x, power_y, (0, 200, 0))
    )
                power_duration = 5000   
                power_end_time = pygame.time.get_ticks() + power_duration
                power_active = True
                power_y = -5000
                power_x = random.randint(power_r, width - power_r)
                if not power1_sound_playing:
                    power1_sound.play()
                    pygame.time.set_timer(POWER1_SOUND_STOP, 6000)
                    power1_sound_playing = True
                 
            if player_rect.colliderect(p_rect):
                for _ in range(15):
                    particles.append(
            Particle(p_x, p_y, (50, 150, 255))
    )   
                powe_sound.play()
                p_a = True
                power2_duration = POWER_TIME
                p_end_time = pygame.time.       get_ticks() + POWER_TIME
                p_y = -3000
                p_x = random.randint(p_r, width - p_r)
                
            if power_active and pygame.time.get_ticks() > power_end_time:
                power_active = False
        
            if p_a and pygame.time.get_ticks() > p_end_time:
                p_a = False
                    
            if border_rect.colliderect(p_rect):
                p_y = -3000
                p_x = random.randint(p_r, width - p_r)     
                                                        
            if border_rect.colliderect(ball_rect):
                if power_active:
                    ball_y = -ball_r
                    ball_x = random.randint(ball_r, width - ball_r)
                    if ball_s >= s_limit:
                        ball_s = 15
                    if ball_s <= s_limit:
                        ball_s += 0.2   
                
                if not power_active:
                    lives -= 1
                    ball_y = -ball_r
                    ball_x = random.randint(ball_r, width - ball_r)
                    live_minus.play()
                    if ball_s >= s_limit:
                        ball_s = 15
                    if ball_s <= s_limit:
                        ball_s += 0.2   
                
            if border_rect.colliderect(power_rect):
                power_y = -5000
                power_x = random.randint(power_r, width - power_r)   
            
            if score >= 50 and not level_finished:
                level_finished = True
                unlock_next_level(
                current_level_num)
                game_state = "ending"
            
            if lives == 0:
                game_state = "ending"
                  
            if p_a:
                color = (50,150,255, 100)
        
            elif power_active:
                color = (0,200,0, 100) 
        
            else:
                 color = (255,255,0, 100) 
            
            update_volcano_bursts()
            win.fill(white)
            win.blit(green_bg_img, (0, bg_y1))
            win.blit(green_bg_img, (0, bg_y2))
            win.blit(border_img, (0, b_y+100)) 
            current_bar_y=POWER_BAR_Y
            pygame.draw.rect(win, (200,200,200), level_pause)
            pause_txt = font.render("| |", True, black)
            win.blit(pause_txt, (level_pause.x+1.5 , level_pause.y))
            
            if shadow_enemy["state"] == "single":
                win.blit(stone_enemy_img, (shadow_enemy["x"], shadow_enemy["y"]))

            else:
                for c in shadow_enemy["clones"]:
                    win.blit(stone_enemy_img, (c["x"], c["y"]))
            
            player_trail.append((player_x, player_y)) 
            if len(player_trail) > MAX_TRAIL:
                player_trail.pop(0)
            for i, pos in enumerate(player_trail):
                alpha = int(255 * (i / MAX_TRAIL))
                trail_surf = pygame.Surface((player_w, player_h), pygame.SRCALPHA)
                trail_surf.fill(color)  
                win.blit(trail_surf, pos)   
           
            if p_a:
                win.blit(blue_img, (player_x, player_y))
            elif power_active:
                win.blit(green_img, (player_x, player_y))
            else:
                win.blit(slide_img, (player_x, player_y))
                
            x = width - 180
            y = height - 200
            if now < power2_ready_time:
                cooldown_img = power2use.copy()
                cooldown_img.fill((0, 0, 0, 180), special_flags=pygame.BLEND_RGBA_SUB)
                win.blit(cooldown_img, (x, y))

                progress = 1 - ((power2_ready_time - now) / POWER2_COOLDOWN)
                h = power2use.get_height()
                fill_h = int(h * progress)

                overlay = pygame.Surface(
        (power2use.get_width(), fill_h),
        pygame.SRCALPHA
    )
                overlay.fill((50, 150, 255, 120))  

                win.blit(
        overlay,
        (x, y + h - fill_h)
    )
            else:
                win.blit(power2use, (x, y))
    
            now = pygame.time.get_ticks()

            if now < power_ready_time:
                cooldown_img = power1use.copy()
                cooldown_img.fill((0, 0, 0, 180), special_flags=pygame.BLEND_RGBA_SUB)
                win.blit(cooldown_img, (20, height-200))

                progress = 1 - ((power_ready_time - now) / POWER_COOLDOWN)
                h = power1use.get_height()
                fill_h = int(h * progress)

                overlay = pygame.Surface(
        (power1use.get_width(), fill_h),
        pygame.SRCALPHA
    )
                overlay.fill((0, 255, 0, 120))

                win.blit(
        overlay,
        (20, height-200 + h - fill_h)
    )

            else:
                win.blit(power1use, (20, height-200))
            
            if power_active:
                win.blit(font.render("INVINCIBLE", True, (0,200,0)),
             (POWER_BAR_X , current_bar_y - 38))
             
            if power_active:
                remaining = max(0, power_end_time - pygame.time.get_ticks())

                progress = remaining / power_duration
                progress = max(0, min(1, progress))

                bar_width = int(POWER_BAR_W * progress)

                pygame.draw.rect(
            win, (180, 180, 180),
        (POWER_BAR_X, current_bar_y, POWER_BAR_W, POWER_BAR_H)
    )

                pygame.draw.rect(
        win, (0, 220, 0),
        (POWER_BAR_X, current_bar_y, bar_width, POWER_BAR_H)
    )
    
                current_bar_y += POWER_BAR_H + 10

                if remaining <= 0:
                    power_active = False
                
        if p_a:
            win.blit(font.render("2 × score", True, blue),
             (POWER_BAR_X , POWER_BAR_Y+80))
    
        if p_a:
            remaining = max(0, p_end_time - pygame.time.get_ticks())

            progress = remaining / power2_duration
            
            progress = max(0, min(1, progress))

            bar_width = int(POWER_BAR_W * progress)

            pygame.draw.rect(
        win, (180, 180, 180),
        (POWER_BAR_X, current_bar_y+20, POWER_BAR_W, POWER_BAR_H)
    )

            pygame.draw.rect(
        win, (50, 150, 255),  
        (POWER_BAR_X, current_bar_y+20, bar_width, POWER_BAR_H)
    )

            if remaining <= 0:
                p_a = False
            
        draw_damage_popups(win, damage_popups, font_small)
        
        if power_active:
            cx = player_x + player_w // 2
            cy = player_y + player_h // 2            
            draw_glow(win, (cx, cy), 100, (0, 120, 255), 80)
                        
        for i in range(lives):
             win.blit(heart_img, (width - (i + 1) * 45 - 20, 20))
      
        for p in particles[:]:
            p.update()
            p.draw(win)
            if p.life <= 0:
                particles.remove(p)
        
        target_text = font.render(f"Target: {50}",True,black)
        win.blit(target_text,(width-230,70))
        win.blit(power_img, (power_x - 20, power_y - 20))
        
        win.blit(power2_img, (p_x - 20, p_y - 20))     
        win.blit(ball_img, (ball_x - 25, ball_y - 25))
        
        if burst_enemy["active"]:
            win.blit(red_enemy_img, (burst_enemy["x"], burst_enemy["y"]))
            
        draw_volcano_bursts(win)
        
        for enemy in green_enemies:
            win.blit(green_enemy_img, (enemy["x"], enemy["y"]))

        for seed in seeds:
            win.blit(seed_img, (seed["x"], seed["y"]))
        
        if double > 9:
            available1_text = font.render("9+",True,black)
        if double <= 9:
            available1_text = font.render(f"{double}",True,black)
        if power1 > 9:
            available_text = font.render("9+",True,black)
        if power1 <= 9:
            available_text = font.render(f"{power1}",True,black)
            
        win.blit(available_text,(120,height-190))
        win.blit(available1_text,(width-80,height-190))
        score_text = font.render(f"score: {score}", True, black)
        win.blit(score_text, (30,30))
        pygame.display.update()
        clock.tick(FPS)
        continue
                                              
    if game_state == "ending":
        win.fill(white)

        if current_level_num == 6:
            level_completed = boss_defeated
        else:
            target = LEVEL_TARGETS[current_level_num]
            level_completed = score >= target
        
        if level_completed:
            win.blit(Menu_img,pause_menu)
            win.blit(next_img,next_rect)
            end_text = menu_font.render(f"Level {current_level_num} Completed!",True,black)
            win.blit(end_text,(80,300))
            
        else:
            win.blit(Menu_img,pause_menu)
            win.blit(retry_img,retry_rect)
            end2_text = menu_font.render(f"Level {current_level_num} Failed!",True,black)
            win.blit(end2_text,(110,300))
        
        # CALCULATE STARS FIRST
        if level_completed:                
            stars_earned = max(0, min(3, lives))
            base, bonus, total = calculate_level_reward(current_level_num, stars_earned)
            line1 = font.render(f"Coins: {base}", True, black)
            line2 = font.render(f"3 Star Bonus: {bonus}", True, black)
            line3 = font.render(f"Total: {total}", True, black)

            win.blit(line1, (200, 600))
            win.blit(line2, (200, 650))
            win.blit(line3, (200, 700))
            if not coins_saved:
                coins += total
                update_value("coins", coins)
                coins_saved = True

            update_level_stars(
            current_level_num, stars_earned)
            
        else:
            stars_earned = 0

        TOTAL_STARS = 3
        STAR_GAP = 120
        total_width = TOTAL_STARS * STAR_GAP
        star_x = width // 2 - total_width // 2
        y = 450

        # DRAW STARS
        for i in range(3):
            if i < stars_earned:
                win.blit(star_img, (star_x + i * STAR_GAP, y))
            else:
                win.blit(grey_img, (star_x + i * STAR_GAP, y))

        # SOUND (ONLY ONCE)
        if not gameover_sound_played:
            powe_sound.stop()
            boss_intro.stop()
            laser_sound.stop()
            power1_sound.stop()
            live_minus.stop()
            pygame.mixer.music.stop()

            if level_completed:
                ending_sound.play()
            else:
                sad_sound.play()

            gameover_sound_played = True
            
        pygame.display.update()
        clock.tick(FPS)
               
    if game_state == "menu":
        win.fill(white) 
        coin_text = font.render(f" ×{coins}", True, black)
        
        high_text = font.render(f"Highscore: {highscore}", True, black)
        win.blit(shop_img,(play_x+110,play_y+200))
        win.blit(coin_text,(width-150,10))
        win.blit(level_img,(play_x+110,play_y))
        win.blit(coin_img,(width-200,5))
        win.blit(high_text,(2,10))
        win.blit(h_img,(play_x+110,play_y+100))
        win.blit(Quit_img,cut_rect)
        win.blit(play_img,(play_x+110,play_y-100))
        win.blit(name_img,(play_x-100,play_y-400))
        if btn_effect_active:
            overlay = pygame.Surface(btn_effect_rect.size, pygame.SRCALPHA)
            overlay.fill((20, 60, 140, 140))
            win.blit(btn_effect_img, btn_effect_rect)
            win.blit(overlay, btn_effect_rect)
            
        pygame.time.delay(100)  
        pygame.display.update()  
        clock.tick(FPS)
        continue   
    
    if game_state == "phase 1":
        win.fill(white)
        win.blit(bg_img, (0,0))
        pygame.draw.rect(win, blue,quit_rect)
        worm_time += 1

        win.blit(next_stage_img, (arrow_x, arrow_y))
        draw_worm_crawl(
    win,
    arrow_img,
    arrow_x,
    arrow_y,
    worm_time
)    
        
        max_unlocked = get_max_unlocked_level()
        if max_unlocked >= 1:
            win.blit(level_imgs[0], level1_rect)
            draw_level_stars(win, 1, 100, 320, small_star_img, empty_star_img)
        else:
            win.blit(locked_img, level1_rect)

        if max_unlocked >= 2:
            win.blit(level_imgs[1], level2_rect)
            draw_level_stars(win, 2, 500, 320, small_star_img, empty_star_img)
        else:
            win.blit(locked_img, level2_rect)

        if max_unlocked >= 3:
            win.blit(level_imgs[2], level3_rect)
            draw_level_stars(win, 3, 100, 610, small_star_img, empty_star_img)
        else:
            win.blit(locked_img, level3_rect)

        if max_unlocked >= 4:
            win.blit(level_imgs[3], level4_rect)
            draw_level_stars(win, 4, 500, 610, small_star_img, empty_star_img)
        else:
            win.blit(locked_img, level4_rect)

        if max_unlocked >= 5:
            win.blit(level_imgs[4], level5_rect)
            draw_level_stars(win, 5, 100, 900, small_star_img, empty_star_img)
        else:
            win.blit(locked_img, level5_rect)

        if max_unlocked >= 6:
            win.blit(level_imgs[5], level6_rect)
            draw_level_stars(win, 6, 500, 900, small_star_img, empty_star_img)
        else:
            win.blit(locked_img, level6_rect)
                
        q_text = font.render("<",True,black)
        win.blit(Level_img,(width/2-130,5))
        win.blit(q_text,(5,10))
        pygame.display.update()
        clock.tick(FPS)
        continue
    
    if game_state == "phase 2":
        win.fill(white)
        win.blit(green_bg_img, (0,0))
        pygame.draw.rect(win, blue,quit_rect)
        win.blit(previous_stage_img, previous_stage)
        max_unlocked = get_max_unlocked_level()
        if max_unlocked >= 7:
            win.blit(level_imgs[6], level7_rect)
            draw_level_stars(win, 7, 100, 320, small_star_img, empty_star_img)
        else:
            win.blit(locked_img, level7_rect)

        if max_unlocked >= 8:
            win.blit(level_imgs[7], level8_rect)
            draw_level_stars(win, 8, 500, 320, small_star_img, empty_star_img)
        else:
            win.blit(locked_img, level8_rect)

        if max_unlocked >= 9:
            win.blit(level_imgs[8], level3_rect)
            draw_level_stars(win, 9, 100, 610, small_star_img, empty_star_img)
        else:
            win.blit(locked_img, level9_rect)
            
        q_text = font.render("<",True,black)
        win.blit(q_text,(5,10))
        pygame.display.update()
        clock.tick(FPS)
        continue
                                           
    if game_state == "play" and paused == True:
        win.fill(white)
        win.blit(leave_img,(play_x+120,play_y+20))
        win.blit(menu_img,(play_x+120,play_y+290))
        win.blit(continue_img,(play_x+120,play_y+110))
        win.blit(restart_img,(play_x+120,play_y+200))
        win.blit(paused_img,(play_x-100,play_y-400))
        pygame.display.update()
        clock.tick(FPS) 
        continue
        
    if game_state == "level pause":
        win.fill(white)
        win.blit(continue_img,pause_continue)
        win.blit(restart_img,pause_restart)
        win.blit(menu_img,pause_menu)
        win.blit(paused_img,(play_x-100,play_y-200))
        pygame.display.update()
        clock.tick(FPS) 
        continue
        
    if game_state == "how to play":
        win.fill(white)
        pygame.draw.rect(win,blue, quit_rect)
        rule1_text = font.render("1. Catch the red ball.",True,red)
        rule2_text = font.render("2. Blue ball gives double score.",True,blue)
        rule3_text = font.render("3. Green ball is invincible power.",True,green)
        rule4_text = font.render("4. Robots are dangerous avoid it.",True,black)
        rule5_text = font.render("5. You can buy powerup from shop.",True,yellow)
        q_text = font.render("<",True,black)
        
        win.blit(rule_img,(200,5))
        win.blit(rule1_text,(5,100))
        win.blit(rule2_text,(5,150))
        win.blit(rule3_text,(5,200))
        win.blit(rule4_text,(5,250))
        win.blit(rule5_text,(5,300))
        win.blit(q_text,(5,10))
        pygame.display.update()
        clock.tick(FPS)
        continue
        
    if game_state == "shop":
        win.blit(shop_bg, (0, 0))     
        pygame.draw.rect(win,blue,quit_rect)
        q_text = font.render("<",True,black)
        duration_text = font.render("Duration = 15 sec", True, white)
        coin_text = font.render(f" ×{coins}", True, white)
        
        win.blit(coin_text,(width-150,10)) 
        win.blit(duration_text,(350 ,490))
        win.blit(duration_text,(350 ,990))
        win.blit(double_img,(10 ,650))
        owned_text = font.render(f"Owned: {power1}", True, white)
        owned1_text = font.render(f"Owned: {double}", True, white)
        
        win.blit(owned_text,(10 ,490))
        win.blit(owned1_text,(10 ,990))
       
        win.blit(q_text,(5,10))
        win.blit(coin_img,(width-200,5))
        win.blit(Power_img,(10 ,200))
      
        win.blit(Coin_img,(395  ,260))
        win.blit(Coin_img,(385  ,760))
        pygame.draw.rect(win,blue,skin_buy_rect)  
        pygame.display.update()
        clock.tick(FPS)
        continue
    
    if game_state == "play":    
        if not paused:
            bg_y1 += bg_speed
            bg_y2 += bg_speed
            if bg_y1 >= height:
                bg_y1 = -height
            
            if bg_y2 >= height:
                bg_y2 = -height
            ball_y += ball_s
            
            if power1_on_screen:
                power_y += power_speed

            if power2_on_screen:
                p_y += p_s           
            
            if not power_active and not power1_on_screen:
                power1_on_screen = True
                power_y = -5000
                power_x = random.randint(power_r, width - power_r)


            if not p_a and not power2_on_screen:
                power2_on_screen = True
                p_y = -3000
                p_x = random.randint(p_r, width - p_r)
            
            if power_active and power1_on_screen:
                power1_on_screen = False
                power_y = -5000

            if p_a and power2_on_screen:
                power2_on_screen = False
                p_y = -3000
       
            if score >= 100 and not bonus_spawned:
                bonus_x = random.randint(bonus_r, width - bonus_r)
                bonus_y = -bonus_r * 1.5
                bonus_active = True
                bonus_spawned = True

            if bonus_active:
                bonus_y += bonus_s
                
            if bonus_active and player_rect.colliderect(bonus_rect):
                for _ in range(12):
                    particles.append(
            Particle(bonus_x, bonus_y, yellow))
                spawn_damage_popup(
        damage_popups,
        "+ 100",
        200,
        20,
        (255, 80, 80))
                bonus_sound.play() 
                bonus_active = False
                bonus_y = -bonus_r * 1.5
                coins += 200
                score += 100
                update_value("coins", coins)
                
            if player_rect.colliderect(ball_rect):
                for _ in range(12):
                    particles.append(
            Particle(ball_x, ball_y, (255, 80, 80)))
                if not p_a:
                    score += 1
                    spawn_damage_popup(
        damage_popups,
        "+ 1",
        200,
        20,
        (255, 80, 80))
                    coins += 1
                    ball_y = -ball_r
                    ball_x = random.randint(ball_r,width - ball_r)
                    if ball_s >= s_limit:
                        ball_s = 21
                        catch_sound.play()
                    if ball_s <= s_limit:
                        ball_s += 0.2    
                        catch_sound.play()
                 
                if  p_a:
                    score += 2
                    spawn_damage_popup(
        damage_popups,
        "+ 2",
        200,
        20,
        (255, 80, 80))
                    coins += 2
                    ball_y = -ball_r
                    ball_x = random.randint(ball_r,width - ball_r)
                    if ball_s >= s_limit:
                        ball_s = 21
                        power2_sound.play()
                    if ball_s <= s_limit:
                        ball_s += 0.2   
                        power2_sound.play()
            
            if player_rect.colliderect(power_rect):
                for _ in range(15):
                    particles.append(
        Particle(power_x, power_y, (0, 200, 0))
    )
                power_duration = 5000   
                power_end_time = pygame.time.get_ticks() + power_duration
                power_active = True
                power_y = -5000
                power_x = random.randint(power_r, width - power_r)
                if not power1_sound_playing:
                    power1_sound.play()
                    pygame.time.set_timer(POWER1_SOUND_STOP, 6000)
                    power1_sound_playing = True
                    
            if ball_rect.colliderect(e_rect):
                for _ in range(15):
                    particles.append(
        Particle(e_x, e_y, red)
    )
                ball_y = -ball_r
                ball_x = random.randint(ball_r,width - ball_r)
                 
            if player_rect.colliderect(p_rect):
                for _ in range(15):
                    particles.append(
            Particle(p_x, p_y, (50, 150, 255))
    )   
                powe_sound.play()
                p_a = True
                power2_duration = POWER_TIME
                p_end_time = pygame.time.       get_ticks() + POWER_TIME
                p_y = -3000
                p_x = random.randint(p_r, width - p_r)
                
            if power_active and pygame.time.get_ticks() > power_end_time:
                power_active = False
        
            if p_a and pygame.time.get_ticks() > p_end_time:
                p_a = False
        
            if player_rect.colliderect(e_rect):
                if power_active:
                    e_y = -e_r * 1.5
                    e_x = random.randint(e_r, width - e_r)
                if not power_active:
                    e_y = -e_r * 1.5
                    live_minus.play()
                    lives -= 1
                    
            if border_rect.colliderect(p_rect):
                p_y = -3000
                p_x = random.randint(p_r, width - p_r)                                             
            if border_rect.colliderect(ball_rect):
                if power_active:
                    ball_y = -ball_r
                    ball_x = random.randint(ball_r, width - ball_r)
                    if ball_s >= s_limit:
                        ball_s = 21
                    if ball_s <= s_limit:
                        ball_s += 0.2   
                
                if not power_active:
                    lives -= 1
                    ball_y = -ball_r
                    ball_x = random.randint(ball_r, width - ball_r)
                    live_minus.play()
                    if ball_s >= s_limit:
                        ball_s = 21
                    if ball_s <= s_limit:
                        ball_s += 0.2   
                
            if border_rect.colliderect(power_rect):
                power_y = -5000
                power_x = random.randint(power_r, width - power_r)   
              
            if score >= 20:
                e_y += e_s
                                           
            if border_rect.colliderect(e_rect):
                e_y = -e_r * 2
                e_x = random.randint(e_r,width - e_r)
        
            if lives == 0:
                game_state = "gameover"
                pygame.mixer.music.stop()
                music_playing = False
                    
            if score >= 20 and game_state == "gameover":
                ending_sound.play()  
                pygame.mixer.music.stop()
                music_playing = False
                    
            if score >= 6 and game_state == "gameover" and score <= 19:
                sad_sound.play()       
                pygame.mixer.music.stop()
                music_playing = False
                
            if score >= 35:
                player_center_x = player_x + player_w // 2
                enemy_center_x = e_x

                if enemy_center_x < player_center_x:
                    e_x += e_x_speed
                elif enemy_center_x > player_center_x:
                    e_x -= e_x_speed   
            e_x = max(e_r, min(e_x, width - e_r))
     
             
            
            if score >= 70:
                e_x_speed = 3
                
        win.fill(white)
        win.blit(bg_img, (0, bg_y1))
        win.blit(bg_img, (0, bg_y2))
        win.blit(border_img, (0, b_y+100))
        current_bar_y = POWER_BAR_Y
        
        draw_damage_popups(win, damage_popups, font_small)
        
        now = pygame.time.get_ticks()
        x = width - 180
        y = height - 200

        if now < power2_ready_time:
            cooldown_img = power2use.copy()
            cooldown_img.fill((0, 0, 0, 180), special_flags=pygame.BLEND_RGBA_SUB)
            win.blit(cooldown_img, (x, y))

            progress = 1 - ((power2_ready_time - now) / POWER2_COOLDOWN)
            h = power2use.get_height()
            fill_h = int(h * progress)

            overlay = pygame.Surface(
        (power2use.get_width(), fill_h),
        pygame.SRCALPHA
    )
            overlay.fill((50, 150, 255, 120))  

            win.blit(
        overlay,
        (x, y + h - fill_h)
    )
        else:
            win.blit(power2use, (x, y))
    
        now = pygame.time.get_ticks()

        if now < power_ready_time:
            cooldown_img = power1use.copy()
            cooldown_img.fill((0, 0, 0, 180), special_flags=pygame.BLEND_RGBA_SUB)
            win.blit(cooldown_img, (20, height-200))

            progress = 1 - ((power_ready_time - now) / POWER_COOLDOWN)
            h = power1use.get_height()
            fill_h = int(h * progress)

            overlay = pygame.Surface(
        (power1use.get_width(), fill_h),
        pygame.SRCALPHA
    )
            overlay.fill((0, 255, 0, 120))

            win.blit(
        overlay,
        (20, height-200 + h - fill_h)
    )

        else:
            win.blit(power1use, (20, height-200))
    
        pygame.draw.rect(win, (200,200,200), PAUSE_BTN)
        pause_txt = font.render("| |", True, black)
        win.blit(pause_txt, (PAUSE_BTN.x+1.5 , PAUSE_BTN.y))
        
        player_trail.append((player_x, player_y)) 
        if len(player_trail) > MAX_TRAIL:
            player_trail.pop(0)
        for i, pos in enumerate(player_trail):
            trail_surf = pygame.Surface((player_w, player_h), pygame.SRCALPHA)
            trail_surf.fill(color)
            win.blit(trail_surf, pos)

        if p_a:
            win.blit(blue_img, (player_x, player_y))
        elif power_active:
            win.blit(green_img, (player_x, player_y))
        else:
            win.blit(slide_img, (player_x, player_y))
        
        if power_active:
            win.blit(font.render("INVINCIBLE", True, (0,200,0)),
             (POWER_BAR_X , current_bar_y - 38))
        
        if bonus_active:
            win.blit(yellow_img, (bonus_x - bonus_r, bonus_y - bonus_r))
    
        if power_active:
            remaining = max(0, power_end_time - pygame.time.get_ticks())

            progress = remaining / power_duration
            progress = max(0, min(1, progress))

            bar_width = int(POWER_BAR_W * progress)

            pygame.draw.rect(
            win, (180, 180, 180),
        (POWER_BAR_X, current_bar_y, POWER_BAR_W, POWER_BAR_H)
    )

            pygame.draw.rect(
        win, (0, 220, 0),
        (POWER_BAR_X, current_bar_y, bar_width, POWER_BAR_H)
    )
    
            current_bar_y += POWER_BAR_H + 10

            if remaining <= 0:
                power_active = False
                
        if p_a:
            win.blit(font.render("2 × score", True, blue),
             (POWER_BAR_X , POWER_BAR_Y+80))
    
        if p_a:
            remaining = max(0, p_end_time - pygame.time.get_ticks())

            progress = remaining / power2_duration
            
            progress = max(0, min(1, progress))

            bar_width = int(POWER_BAR_W * progress)

            pygame.draw.rect(
        win, (180, 180, 180),
        (POWER_BAR_X, current_bar_y+20, POWER_BAR_W, POWER_BAR_H)
    )

            pygame.draw.rect(
        win, (50, 150, 255),  
        (POWER_BAR_X, current_bar_y+20, bar_width, POWER_BAR_H)
    )

            if remaining <= 0:
                p_a = False
        
        if power_active:
            cx = player_x + player_w // 2
            cy = player_y + player_h // 2            
            draw_glow(win, (cx, cy), 100, (0, 120, 255), 80)
                        
        for i in range(lives):
             win.blit(heart_img, (width - (i + 1) * 45 - 20, 20))
      
        for p in particles[:]:
            p.update()
            p.draw(win)
            if p.life <= 0:
                particles.remove(p)
      
        win.blit(power_img, (power_x - 20, power_y - 20))
        
        win.blit(power2_img, (p_x - 20, p_y - 20))     
        win.blit(ball_img, (ball_x - 25, ball_y - 25))
        
        win.blit(enemy_img, (e_x - 25, e_y - 25)) 
        
        speed_text = font.render(f"speed: {ball_s:.1f}", True, black)
        score_text = font.render(f"score: {score}", True, black)
        high_text = font.render(f"Highscore: {highscore}", True, black)
        
        if double > 9:
            available1_text = font.render("9+",True,black)
        if double <= 9:
            available1_text = font.render(f"{double}",True,black)
        if power1 > 9:
            available_text = font.render("9+",True,black)
        if power1 <= 9:
            available_text = font.render(f"{power1}",True,black)
            
        win.blit(available_text,(120,height-190))
        win.blit(available1_text,(width-80,height-190))
        win.blit(high_text, (30, 110))
        win.blit(score_text, (30,30))
        win.blit(speed_text,(30,70))
        pygame.display.update()
        clock.tick(FPS)    
                      
    if game_state == "gameover":
        if not coins_saved:
            update_value("coins", coins)
            coins_saved = True
            
        win.fill(white)
        pygame.mixer.music.stop()
        music_playing = False
        if score <= 5 and game_state == "gameover" and score > 0:
            noob_text = font.render("HAG DIYA ", True, black)
            win.blit(noob_text,(width // 2 - 180, height // 3))
            if not gameover_sound_played: 
                sad_sound.play()
                gameover_sound_played = True
 
        if score == 0 and game_state == "gameover":
            noob_text = font.render("YOU ULTRA NOOB", True, black)
            win.blit(noob_text , (width // 2 - 180, height // 3)) 
            
            if not gameover_sound_played: 
                sad_sound.play()
                gameover_sound_played = True   
            
        if game_state == "gameover":
            over_text = menu_font.render(f"Game over!",True,black)
            score_text = menu_font.render(f"Your score = {score}",True,black)
            win.blit(score_text,(width // 3 - 180, height // 4))
            win.blit(over_text,(width // 2 - 180, height // 7.5))
            pygame.draw.rect(win, blue, over_rect)
            win.blit(menu_img,menu2_rect)
            win.blit(leave_img,over_rect)
            win.blit(restart_img,restart1_rect)
        
        pygame.display.update()
        pygame.mixer.music.stop()