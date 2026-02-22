import pygame
import random
import math
import sys
from saves import *

# -------------------------
# BACKGROUND
# -------------------------

def draw_background(win, width, height):
    for y in range(0, height, 4):
        c = 245 - y * 0.05
        pygame.draw.rect(win, (c, c, 255), (0, y, width, 4))


# -------------------------
# GLOW EFFECT
# -------------------------

def draw_glow(win, center, radius, color, alpha):
    glow = pygame.Surface((radius * 2, radius * 2), pygame.SRCALPHA)
    pygame.draw.circle(glow, (*color, alpha), (radius, radius), radius)
    win.blit(glow, (center[0] - radius, center[1] - radius))


# -------------------------
# PARTICLE CLASS
# -------------------------

class Particle:
    def __init__(self, x, y, color):
        self.x = x
        self.y = y
        self.radius = random.randint(2, 7)
        self.color = color
        self.vx = random.uniform(-3, 3)
        self.vy = random.uniform(-3, -1)
        self.life = random.randint(15, 25)

    def update(self):
        self.x += self.vx
        self.y += self.vy
        self.vy += 0.2
        self.life -= 1

    def draw(self, win):
        pygame.draw.circle(
            win,
            self.color,
            (int(self.x), int(self.y)),
            self.radius
        )

def calculate_stars(lives):
    if lives >= 3:
        return 3
    elif lives == 2:
        return 2
    elif lives == 1:
        return 1
    return 0


def save_level_stars(level, earned, level_stars):
    level_stars[level] = max(level_stars[level], earned)


def ensure_music():
    if not pygame.mixer.music.get_busy():
        pygame.mixer.music.play(-1)
        
def draw_player_hp_bar(surface, current_hp, max_hp,
                       x, y, w, h):
    ratio = max(0, current_hp / max_hp)

    bg_rect = pygame.Rect(x, y, w, h)
    pygame.draw.rect(surface, (30, 30, 30), bg_rect, border_radius=6)

    fill_rect = pygame.Rect(x, y, int(w * ratio), h)
    pygame.draw.rect(surface, (60, 220, 255), fill_rect, border_radius=6)

    pygame.draw.rect(surface, (255, 255, 255), bg_rect, 2, border_radius=6)


def draw_worm_crawl(surface, img, x, y, t):
    strip_h = 4
    amp = 12
    speed = 0.08

    w, h = img.get_size()

    for i in range(0, h, strip_h):
        strip = img.subsurface((0, i, w, strip_h))
        depth = 1 - (i / h)
        offset = math.sin(t * speed - i * 0.15) * amp * depth
        surface.blit(strip, (x, y + i + offset))


def extract_arrow(img):
    w, h = img.get_size()
    arrow = pygame.Surface((w, h), pygame.SRCALPHA)

    for x in range(w):
        for y in range(h):
            r, g, b, a = img.get_at((x, y))
            if r > 180 and g > 120 and b < 140:
                arrow.set_at((x, y), (r, g, b, a))
            else:
                arrow.set_at((x, y), (0, 0, 0, 0))

    return arrow

# ------------------------------
# 💥 Damage Popups
# ------------------------------

def spawn_damage_popup(popups, text, x, y, color):
    popups.append({
        "text": text,
        "x": x,
        "y": y,
        "start_y": y,
        "spawn_time": pygame.time.get_ticks(),
        "color": color
    })


def draw_damage_popups(win, popups, font):
    now = pygame.time.get_ticks()

    for popup in popups[:]:
        elapsed = now - popup["spawn_time"]

        if elapsed > 700:
            popups.remove(popup)
            continue

        popup["y"] = popup["start_y"] - elapsed * 0.05
        alpha = max(0, 255 - int(elapsed * 0.4))

        surf = font.render(popup["text"], True, popup["color"])
        surf.set_alpha(alpha)

        win.blit(surf, (popup["x"], popup["y"]))

def update_draw_blasts(win, blasts, player_rect):
    now = pygame.time.get_ticks()
    damage = 0

    for blast in blasts[:]:
        elapsed = now - blast["spawn_time"]
        blast["radius"] += 6

        alpha = max(0, 200 - elapsed)

        if blast["radius"] >= blast["max_radius"]:
            blasts.remove(blast)
            continue

        surf = pygame.Surface(
            (blast["radius"] * 2, blast["radius"] * 2),
            pygame.SRCALPHA
        )

        pygame.draw.circle(
            surf,
            (255, 160, 40, alpha),
            (blast["radius"], blast["radius"]),
            blast["radius"],
            3
        )

        win.blit(
            surf,
            (blast["x"] - blast["radius"],
             blast["y"] - blast["radius"])
        )

        if not blast["hit"]:
            dx = player_rect.centerx - blast["x"]
            dy = player_rect.centery - blast["y"]

            if dx * dx + dy * dy < blast["radius"] ** 2:
                blast["hit"] = True
                damage = blast["damage"]

    return damage

def handle_level_click(game_state,
                       levels,
                       mouse_pos,
                       click_sound):
    
    max_unlocked = get_max_unlocked_level()
    for lvl, data in levels.items():
        if lvl > max_unlocked:
            continue

        if game_state == data["phase"] and \
           data["rect"].collidepoint(mouse_pos):

            click_sound.play()

            return {
                "selected_level": lvl,
                "current_level_num": lvl,
                "current_level_name": f"level {lvl}",
                "game_state": "level clicked",
                "click_time": pygame.time.get_ticks()
            }

    return None
    
class AutoScreen:
    def __init__(self, design_w, design_h):
        self.design_w = design_w
        self.design_h = design_h

        info = pygame.display.Info()
        self.screen_w = info.current_w
        self.screen_h = info.current_h

        # real screen
        self.real_screen = pygame.display.set_mode(
            (self.screen_w, self.screen_h),
            pygame.FULLSCREEN
        )

        # virtual drawing surface
        self.surface = pygame.Surface((design_w, design_h))

        # ---- AUTO HOOK DISPLAY UPDATE ----
        self._old_flip = pygame.display.flip
        self._old_update = pygame.display.update

        pygame.display.flip = self.flip
        pygame.display.update = self.flip

    def get_surface(self):
        return self.surface

    def flip(self):
        scaled = pygame.transform.smoothscale(
            self.surface,
            (self.screen_w, self.screen_h)
        )

        self.real_screen.blit(scaled, (0, 0))
        self._old_flip()     
        
def draw_level_stars(win, level, x, y, star_img, empty_star_img):
    stars = get_level_stars(level)

    spacing = 60
    start_x = x

    for i in range(3):
        if i < stars:
            win.blit(star_img, (start_x + i*spacing, y))
        else:
            win.blit(empty_star_img, (start_x + i*spacing, y))

def power_allowed(level_num):
    return level_num in (7, 8, 9)
    
LEVEL_REWARDS = {
    1: 50,
    2: 70,
    3: 90,
    4: 120,
    5: 150,
    6: 400,
    7: 250,
    8: 300,
    9: 400
}

def calculate_level_reward(level_num, stars):
    
    # base reward from dictionary
    base_price = LEVEL_REWARDS.get(level_num, 0)

    three_star_bonus = 0

    # bonus only if 3 stars
    if stars == 3:
        three_star_bonus = base_price * 2

    total = base_price + three_star_bonus

    return base_price, three_star_bonus, total