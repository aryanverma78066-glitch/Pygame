import pygame
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
os.chdir(BASE_DIR)

pygame.mixer.init()   
 
def make_circle(surface):
    size = surface.get_size()
    circle_surf = pygame.Surface(size, pygame.SRCALPHA)

    pygame.draw.circle(
        circle_surf,
        (255, 255, 255),
        (size[0] // 2, size[1] // 2),
        size[0] // 2
    )

    surface.blit(circle_surf, (0, 0), special_flags=pygame.BLEND_RGBA_MULT)
    return surface         
    
# -------- MUSIC --------
pygame.mixer.music.load("asset/sound/retro-arcade-game-music-297305.mp3")     

boss_intro = pygame.mixer.Sound("asset/sound/boss_intro.mp3")

laser_sound = pygame.mixer.Sound("asset/sound/laser.wav")

level1_voice = pygame.mixer.Sound("asset/sound/level1.mp3")

level2_voice = pygame.mixer.Sound("asset/sound/level2.mp3")

level3_voice = pygame.mixer.Sound("asset/sound/level3.mp3")

level4_voice = pygame.mixer.Sound("asset/sound/level4.mp3")

level5_voice = pygame.mixer.Sound("asset/sound/level5.mp3")

level6_voice = pygame.mixer.Sound("asset/sound/level6.mp3")
level6_voice.set_volume(1.0)

level7_voice = pygame.mixer.Sound("asset/sound/level7.mp3")

level8_voice = pygame.mixer.Sound("asset/sound/level8.mp3")

level9_voice = pygame.mixer.Sound("asset/sound/level9.mp3")

count3 = pygame.mixer.Sound("asset/sound/timer3.mp3")

count2 = pygame.mixer.Sound("asset/sound/timer2.mp3")

count1 = pygame.mixer.Sound("asset/sound/timer1.mp3")

go_sound = pygame.mixer.Sound("asset/sound/go.mp3")

bonus_sound = pygame.mixer.Sound("asset/sound/mixkit-game-success-alert-2039.wav")   

click_sound = pygame.mixer.Sound("asset/sound/click.ogg")   

money_sound = pygame.mixer.Sound("asset/sound/ka_ching.mp3")  
 
catch_sound = pygame.mixer.Sound("asset/sound/mixkit-winning-a-coin-video-game-2069.wav")

power2_sound = pygame.mixer.Sound("asset/sound/mixkit-basketball-ball-hitting-the-net-2084.wav")

powe_sound = pygame.mixer.Sound("asset/sound/spell-aura-magical-sound-effect-451421.mp3")

ending_sound = pygame.mixer.Sound("asset/sound/mixkit-game-level-completed-2059.wav")

sad_sound = pygame.mixer.Sound("asset/sound/mixkit-sad-game-over-trombone-471.wav")

power1_sound = pygame.mixer.Sound("asset/sound/reliable-safe-327618.mp3")

live_minus = pygame.mixer.Sound("asset/sound/Minecraft Damage (Oof) - QuickSounds.com.wav")

shoot_sound = pygame.mixer.Sound("asset/sound/shoot.mp3")

missile_sound = pygame.mixer.Sound("asset/sound/missile.mp3")

blast_sound = pygame.mixer.Sound("asset/sound/rocket blast.mp3")

# ---------- Images ----------

shop_bg = pygame.image.load("asset/picture/retro_shop_bg.png").convert()

boss1_img = pygame.image.load("asset/picture/boss_1.png").convert_alpha()

boss2_img = pygame.image.load("asset/picture/boss_2.png").convert_alpha()

boss3_img = pygame.image.load("asset/picture/boss_3.png").convert_alpha()

boss4_img = pygame.image.load("asset/picture/boss_4.png").convert_alpha()

boss5_img = pygame.image.load("asset/picture/boss_5.png").convert_alpha()

boss5_img = pygame.transform.smoothscale(boss5_img, (364, 292))

enemy_img = pygame.image.load("asset/picture/enemy1.png").convert_alpha()
enemy2_img = pygame.image.load("asset/picture/enemy2.png").convert_alpha()
enemy3_img = pygame.image.load("asset/picture/enemy3.png").convert_alpha()
enemy4_img = pygame.image.load("asset/picture/enemy4.png").convert_alpha()

missile_img = pygame.image.load("asset/picture/missile.png").convert_alpha()
missile_img = pygame.transform.smoothscale(missile_img, (40, 92))

drone_img = pygame.image.load("asset/picture/drone.png").convert_alpha()
drone_img = pygame.transform.smoothscale(drone_img, (80, 80))

next_img = pygame.image.load("asset/picture/next_level.png").convert_alpha()
next_img = pygame.transform.smoothscale(next_img, (260, 90))

attack_img = pygame.image.load("asset/picture/attack.png").convert_alpha()
attack_img = pygame.transform.smoothscale(attack_img, (180, 180))

grey_img = pygame.image.load("asset/picture/star_grey.png").convert_alpha()
grey_img = pygame.transform.smoothscale(grey_img, (100,100))

star_img = pygame.image.load("asset/picture/star.png").convert_alpha()
star_img = pygame.transform.smoothscale(star_img, (100, 100))

small_star_img = pygame.image.load("asset/picture/star.png").convert_alpha()
small_star_img = pygame.transform.smoothscale(small_star_img, (40, 40))

empty_star_img = pygame.image.load("asset/picture/star_grey.png").convert_alpha()
empty_star_img = pygame.transform.smoothscale(empty_star_img, (40, 40))

retry_img = pygame.image.load("asset/picture/try again.png").convert_alpha()
retry_img = pygame.transform.smoothscale(retry_img, (260, 90))

Quit_img = pygame.image.load("asset/picture/quits.png").convert()
Quit_img = pygame.transform.smoothscale(Quit_img, (100, 100))

Level_img = pygame.image.load("asset/picture/Levelmenu.png").convert_alpha()
Level_img = pygame.transform.smoothscale(Level_img, (260, 90))

level_imgs = []
for i in range(1, 10):
    img = pygame.image.load(f"asset/picture/level{i}.png").convert_alpha()
    img = pygame.transform.smoothscale(img, (250, 250))
    level_imgs.append(img)
clicked_level_imgs = []
for i in range(1, 9):
    img = pygame.image.load(f"asset/picture/clicked_level{i}.png").convert()
    img = pygame.transform.smoothscale(img, (250, 250))
    clicked_level_imgs.append(img)

bg_img = pygame.image.load("asset/picture/background.jpg").convert()

green_bg_img = pygame.image.load("asset/picture/green_background.png").convert()

bg_dark_img = pygame.image.load("asset/picture/boss background.jpeg").convert()

Menu_img = pygame.image.load("asset/picture/menus.png").convert_alpha()
Menu_img = pygame.transform.smoothscale(Menu_img, (260, 90))

locked_img = pygame.image.load("asset/picture/locked_level.png").convert()
locked_img = pygame.transform.smoothscale(locked_img, (250, 250))

menu_img = pygame.image.load("asset/picture/menu.png").convert()
menu_img = pygame.transform.smoothscale(menu_img, (260, 90))

yellow_img = pygame.image.load("asset/picture/yellow.png").convert_alpha()
yellow_img = pygame.transform.smoothscale(yellow_img, (55, 55))
yellow_img = make_circle(yellow_img)

Coin_img = pygame.image.load("asset/picture/coin.png").convert_alpha()
Coin_img = pygame.transform.smoothscale(Coin_img, (90, 90))
Coin_img = make_circle(Coin_img)

power2use = pygame.image.load("asset/picture/power2.png").convert_alpha()
power2use = pygame.transform.smoothscale(power2use, (140, 140))

double_img = pygame.image.load("asset/picture/double.png").convert_alpha()
double_img = pygame.transform.smoothscale(double_img, (700, 330))

rule_img = pygame.image.load("asset/picture/Rule.png").convert()
rule_img = pygame.transform.smoothscale(rule_img, (260, 90))

power1use = pygame.image.load("asset/picture/power1use.png").convert_alpha()
power1use = pygame.transform.smoothscale(power1use, (140, 140))

level_img = pygame.image.load("asset/picture/level.png").convert()
level_img = pygame.transform.smoothscale(level_img, (260, 90))

shop_img = pygame.image.load("asset/picture/shop.png").convert()
shop_img = pygame.transform.smoothscale(shop_img, (260, 90))

Power_img = pygame.image.load("asset/picture/Power.png").convert_alpha()
Power_img = pygame.transform.smoothscale(Power_img, (700, 280))

skin_img = pygame.image.load("asset/picture/skin_buy.png").convert_alpha()
skin_img = pygame.transform.smoothscale(skin_img, (700, 370))

coin_img = pygame.image.load("asset/picture/coin.png").convert_alpha()
coin_img = pygame.transform.smoothscale(coin_img, (55, 55))
coin_img = make_circle(coin_img)

cut_img = pygame.image.load("asset/picture/cut.png").convert()
cut_img = pygame.transform.smoothscale(cut_img, (260, 90))

paused_img = pygame.image.load("asset/picture/paused.png").convert()
paused_img = pygame.transform.smoothscale(paused_img, (700, 400))

leave_img = pygame.image.load("asset/picture/quit.png").convert()
leave_img = pygame.transform.smoothscale(leave_img, (260, 90))

restart_img = pygame.image.load("asset/picture/restart.png").convert()
restart_img = pygame.transform.smoothscale(restart_img, (260, 90))

continue_img = pygame.image.load("asset/picture/continue.png").convert()
continue_img = pygame.transform.smoothscale(continue_img, (260, 90))

h_img = pygame.image.load("asset/picture/h.png").convert()
h_img = pygame.transform.smoothscale(h_img, (260, 90))

name_img = pygame.image.load("asset/picture/name.png").convert()
name_img = pygame.transform.smoothscale(name_img, (700, 300))

play_img = pygame.image.load("asset/picture/play.png").convert()
play_img = pygame.transform.smoothscale(play_img, (260, 90))

heart_img = pygame.image.load("asset/picture/heart.png").convert_alpha()
heart_img = pygame.transform.smoothscale(heart_img, (40, 40))

power2_img = pygame.image.load("asset/picture/blue ball.png").convert_alpha()
power2_img = pygame.transform.smoothscale(power2_img, (55,55))
power2_img = make_circle(power2_img)

power_img = pygame.image.load("asset/picture/green ball.png").convert_alpha()
power_img = make_circle(power_img)
power_img = pygame.transform.smoothscale(power_img, (55, 55))

ball_img = pygame.image.load("asset/picture/red ball.png").convert_alpha()
ball_img = make_circle(ball_img)
ball_img = pygame.transform.smoothscale(ball_img, (55, 55))

slide_img = pygame.image.load("asset/picture/slide.png").convert()
slide_img = pygame.transform.smoothscale(slide_img, (125,25))

green_img = pygame.image.load("asset/picture/green slide.png").convert()
green_img = pygame.transform.smoothscale(green_img, (125,25))

blue_img = pygame.image.load("asset/picture/blue slide.png").convert()
blue_img = pygame.transform.smoothscale(blue_img, (125, 25))

blank_img = pygame.image.load("asset/picture/blank.png").convert_alpha()
blank_img = pygame.transform.smoothscale(blank_img, (220, 60))

yellow_skin_img = pygame.image.load("asset/picture/yellow slide skin.png").convert_alpha()
yellow_skin_img = pygame.transform.smoothscale(yellow_skin_img, (125, 25))

blue_skin_img = pygame.image.load("asset/picture/blue_skin.png").convert_alpha()
blue_skin_img = pygame.transform.smoothscale(blue_skin_img, (125, 25))

green_skin_img = pygame.image.load("asset/picture/green_skin.png").convert_alpha()
green_skin_img = pygame.transform.smoothscale(green_skin_img, (125, 25))

border_img = pygame.image.load("asset/picture/border.png").convert()
border_img = pygame.transform.smoothscale(border_img, (720, 55/2))

green_enemy_img = pygame.image.load("asset/picture/green_enemy.png").convert_alpha()
green_enemy_img = pygame.transform.smoothscale(green_enemy_img, (55, 55))

red_enemy_img = pygame.image.load("asset/picture/fire_enemy.png").convert_alpha()
red_enemy_img = pygame.transform.smoothscale(red_enemy_img, (55, 55))

stone_enemy_img = pygame.image.load("asset/picture/rock_enemy.png").convert_alpha()
stone_enemy_img = pygame.transform.smoothscale(stone_enemy_img, (55, 55))

seed_img = pygame.image.load("asset/picture/seed.png").convert_alpha()
seed_img = pygame.transform.smoothscale(seed_img, (24, 24))

next_stage_img = pygame.image.load("asset/picture/next_stage.png").convert_alpha()
next_stage_img = pygame.transform.smoothscale(next_stage_img, (250, 200))

previous_stage_img = pygame.image.load("asset/picture/previous.png").convert_alpha()
previous_stage_img = pygame.transform.smoothscale(previous_stage_img, (250, 200))

clicked_level_imgs = []
for i in range(1, 9):
    img = pygame.image.load(f"asset/picture/clicked_level{i}.png").convert_alpha()
    img = pygame.transform.smoothscale(img, (250, 250))
    clicked_level_imgs.append(img)
    
enemy_img = pygame.transform.smoothscale(enemy_img, (55, 55))
enemy2_img = pygame.transform.smoothscale(enemy2_img, (55, 55))
enemy3_img = pygame.transform.smoothscale(enemy3_img, (55,55))
enemy4_img = pygame.transform.smoothscale(enemy4_img, (55 ,55))