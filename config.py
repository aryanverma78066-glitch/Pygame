# config
white = (255,255,255)
blue = (50,150,255)
red = (255,80,80)
black = (0,0,0)
green = (0,200,0)
yellow = (255,255,0)

# player
player_w, player_h = 125, 25
BASE_PLAYER_SPEED = 12
SMOOTH_SPEED = 0.25 
PLAYER_HP_BAR_W = 240
PLAYER_HP_BAR_H = 14
PLAYER_HP_BAR_X = 10
player_hp = 20
attack_x = 10
attack_y = 10
attack_s = 20

#ball
ball_r = 27
ball_s = 12
s_limit = 20.8

#Someting
MAX_TRAIL = 5
MAX_LEVEL = 9
FRAME_W = 64
FRAME_H = 64
play_x = 120
play_w = 500
play_h = 150
SHAKE_DURATION = 300
SHAKE_INTENSITY = 8
CLICK_TIME = 500
design_width = 720
design_height = 1640
FPS = 40

#enemies
e_r = 27
e_s = 5
e_x_speed = 2
e2_r = 27
e2_speed = 5
e2_x_speed = 5
e3_r = 27
e3_speed = 5
e3_x_speed = 5
bonus_r = 27
bonus_s = 4
bg_speed = 4
FOLLOW_SPEED_1 = 2.2   
FOLLOW_SPEED_2 = 1.8   
E2_FALL_SPEED = 6
E2_FOLLOW_X_SPEED = 8

#boss
boss_h = 300
boss_w = 300
BOSS_SHIELD_FLASH_TIME = 150
BOSS_SHIELD_ON_TIME = 10000
BOSS_SHIELD_OFF_TIME = 3000
LASER_ACTIVE_TIME = 3000
LASER_COOLDOWN = 2000
SHIELD_MAX = 100
SHIELD_DRAIN_TIME = 10000
SHIELD_LOAD_TIME  = 3000
boss_zigzag_speed = 5
boss_down_speed = 1.8
BOSS_WAVE_DELAY = 1000 
BOSS_MAX_HP = 90
LASER_WIDTH = 80
LASER_SPEED = 60
SURPRISE_DURATION = 2000
SURPRISE_COOLDOWN = 15000

#surprise attacks
SURPRISE_ATTACKS = ["blink_strike", "drone_swarm", "border_mine"]
DRONE_W = 80
DRONE_H = 80
DRONE_FALL_SPEED = 12
DRONE_CHASE_SPEED = 10
DRONE_LIFE_TIME = 10000
MISSILE_W = 40
MISSILE_H = 92
MISSILE_START_SPEED = 45
MISSILE_FAST_SPEED = 55
MISSILES_PER_SURPRISE = 1
MISSILE_X_DRIFT = 5
MISSILE_WARNING_TIME = 300
MISSILE_COOLDOWN = 1800
MINE_DRONE_W = 60
MINE_DRONE_H = 60
MINE_FALL_SPEED = 12
MINE_EXPLODE_DELAY = 3000
MINE_RADIUS = 240
LASER2_DELAY = 700
BURST_DELAY = 2000

#safe zone
SAFE_ZONE_W = 160
SAFE_ZONE_VISIBLE_TIME = 3000
SAFE_ZONE_RESPAWN_TIME = 5000
SAFE_ZONE_ALPHA = 70

#Powerup
power_r = 27
power_speed = 4
POWER_BAR_W = 200
POWER_BAR_H = 20
POWER_BAR_X = 30
POWER_BAR_Y = 200
POWER_BAR_GAP = 140
POWER_TIME = 6000
buy_power_time = 15000
p_r = 27
p_s = 4
p_t = 5000
DOUBLE_COST = 30
INVINCIBLE_COST = 50
POWER_COOLDOWN = 15000  
POWER2_COOLDOWN = 15000

# levels
LEVEL_NAMES = {
    1: "THE BEGINNING",
    2: "ENEMY FUN",
    3: "CHAOS FALL",
    4: "THE HUNTERS",
    5: "THE NIGHTMARE",
    6: "THE ROBOT",
    7: "THE NATURE",
    8: "THE BRUSTER",
    9: "SHADOW CLONE"
}

level_stars = {
    1: 0,
    2: 0,
    3: 0,
    4: 0,
    5: 0,
    6: 0,
    7: 0,
    8: 0,
    9: 0
}

LEVEL_TARGETS = {
    1: 20,
    2: 30,
    3: 60,
    4: 100,
    5: 100,
    7: 20,
    8: 40,
    9: 50
}

