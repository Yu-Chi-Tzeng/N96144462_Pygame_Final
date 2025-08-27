import pygame
import random
from Config import *
from LevelConfig import LEVELS
from background import Background
from spaceship import Spaceship
from enemy_factory import EnemyFactory
from progress import Progress
from boss_indicator import BossIndicator
from bullet import Bullet
import math
from ending_menu import EndingMenu
from animation import Explosion, Heal, Explosioncat


EnemyFactory.load_images()

class GameModel:
    def __init__(self, user):
        self.user = user
        self.level = user.level
        self.config = LEVELS[user.level]

        self.background = Background(self.config["background"], 0)
        self.spaceship_group = pygame.sprite.GroupSingle(Spaceship())
        self.enemy_group = pygame.sprite.Group()
        self.enemy_bullet_group = pygame.sprite.Group()
        self.animation_group = pygame.sprite.Group()
        self.power_group = pygame.sprite.Group()

        self.enemy_generator_time = 0
        self.enemy_generator_delay = random.randint(*self.config["enemy_delay"])

        self.run = False
        self.wait = False
        self.is_pass = False

        self.money = self.user.money
        self.game_time = 0
        self.start_time = pygame.time.get_ticks()
        self.clear_time = self.config["clear_time"]
        self.progress = Progress(SCREEN_WIDTH, 60, self.game_time, self.clear_time)
        self.power_probability = 0.8
        ship = self.spaceship_group.sprite
        self.boss_indicator = BossIndicator(ship.max_lives)
        self.orbiting_bullets = []  # store bullets with orbit data
        self.ending_menu = EndingMenu(self.user)

        # ---------------- HUD: Weapon icons ----------------
        self.weapon_q = pygame.image.load("Image/weapon/Q.png").convert_alpha()
        self.weapon_w = pygame.image.load("Image/weapon/W.png").convert_alpha()

        # scale them to fit bottom HUD
        self.weapon_q = pygame.transform.scale(self.weapon_q, (70, 70))
        self.weapon_w = pygame.transform.scale(self.weapon_w, (70, 70))

    # ------------------ 更新邏輯 ------------------
    def update(self):
        self.background.update()
        self.spaceship_group.update()
        ship = self.spaceship_group.sprite

        for orbit in self.orbiting_bullets:
            orbit["angle"] += orbit["speed"]
            bx = ship.rect.centerx + orbit["radius"] * math.cos(orbit["angle"])
            by = ship.rect.centery + orbit["radius"] * math.sin(orbit["angle"])
            orbit["bullet"].rect.center = (bx, by)

        # Pass ship rect to each enemy
        for enemy in self.enemy_group.sprites():
            enemy.update(ship.rect)

        self.enemy_bullet_group.update()
        self.animation_group.update()
        self.power_group.update()

        self.game_time = pygame.time.get_ticks() - self.start_time
        self.progress.update(self.game_time)

        self.enemy_generator()
        self.check_for_collisions()
        self.check_for_state()

    def summon_fixed_bullets(self, n=4):
        if self.money < 200:
            return
        
        self.money -= 200

        for _ in range(n):
            x = random.randint(50, SCREEN_WIDTH-50)
            y = random.randint(50, SCREEN_HEIGHT-50)
            bullet = Bullet(x, y, direction=pygame.Vector2(0,0), speed=0)
            bullet.set_image(pygame.image.load("Image/bullet/spaceship_bullet/bullet0.png"), size=(70,70))
            ship = self.spaceship_group.sprite
            ship.bullet_group.add(bullet)

    def summon_orbiting_bullet(self):
        if self.money < 100:
            return
        
        self.money -= 100
        
        ship = self.spaceship_group.sprite
        bullet = Bullet(ship.rect.centerx, ship.rect.centery, direction=pygame.Vector2(0, 0), speed=0)
        bullet.set_image(pygame.image.load("Image/bullet/spaceship_bullet/bullet0.png"), size=(70,70))
        
        bullet.angle = 0
        bullet.orbit_radius = 100
        bullet.orbit_speed = 0.7
        bullet.is_orbiting = True   # <--- tag it
        
        def orbit_update(self_bullet, ship_ref=ship):
            self_bullet.angle += self_bullet.orbit_speed
            self_bullet.rect.centerx = ship_ref.rect.centerx + self_bullet.orbit_radius * math.cos(math.radians(self_bullet.angle))
            self_bullet.rect.centery = ship_ref.rect.centery + self_bullet.orbit_radius * math.sin(math.radians(self_bullet.angle))
        
        bullet.update = orbit_update.__get__(bullet, Bullet)
        
        ship.bullet_group.add(bullet)

    def draw_hud(self, surface):
        """Draw weapon icons + labels on bottom of screen"""
        q_x = 200
        w_x = 400
        y = SCREEN_HEIGHT - 120

        # draw icons
        surface.blit(self.weapon_q, (q_x, y))
        surface.blit(self.weapon_w, (w_x, y))

        # draw labels
        font = pygame.font.SysFont("Comic Sans MS", 18)
        text_q = font.render("    [Q]", True, (0, 0, 0))
        text_w = font.render("    [W]", True, (0, 0, 0))
        surface.blit(text_q, (q_x, y + 75))
        surface.blit(text_w, (w_x, y + 75))

    def enemy_generator(self):
        now = pygame.time.get_ticks()
        if now - self.enemy_generator_time > self.enemy_generator_delay:
            enemy_type = random.choice(self.config["enemies"])
            enemy = EnemyFactory.create(enemy_type, self.enemy_bullet_group)
            self.enemy_group.add(enemy)
            self.enemy_generator_time = now
            self.enemy_generator_delay = random.randint(*self.config["enemy_delay"])

    def check_for_collisions(self):
        ship = self.spaceship_group.sprite

        # Spaceship bullets
        for bullet in getattr(ship, "bullet_group", []):
            enemies_hit = pygame.sprite.spritecollide(bullet, self.enemy_group, True)
            for enemy in enemies_hit:
                self.money += enemy.value
                bullet.set_image(
                    pygame.image.load("Image/bullet/spaceship_bullet/bullet1.png"),
                    size=(70, 70)
                )

                # Make bullet fly straight up
                bullet.direction = pygame.Vector2(0, -1)
                bullet.speed = 5

                # Disable orbiting if it was orbiting
                if getattr(bullet, "is_orbiting", False):
                    bullet.is_orbiting = False
                    # Replace its update method with normal bullet movement
                    bullet.pos = pygame.math.Vector2(bullet.rect.center)

                    def fly_update(self_bullet):
                        self_bullet.pos += self_bullet.direction * self_bullet.speed
                        self_bullet.rect.center = self_bullet.pos
                    bullet.update = fly_update.__get__(bullet, Bullet)

        # Enemy collision with spaceship
        for enemy in self.enemy_group.sprites():
            if pygame.sprite.spritecollide(enemy, self.spaceship_group, False):
                enemy.kill()
                ship.lives -= 1
                self.animation_group.add(Explosioncat(ship.rect.centerx, ship.rect.centery, 75))
                self.boss_indicator.update(ship.lives)

    def check_for_state(self):
        ship = self.spaceship_group.sprite
        if ship.lives <= 0:
            self.game_over()

        if (self.progress.time >= self.progress.clear_time):
            self.game_pass()

    # ------------------ 控制方法 ------------------
    def reset(self):
        self.run = True
        self.wait = False
        self.is_pass = False
        self.spaceship_group.sprite.reset()
        self.enemy_group.empty()
        self.enemy_bullet_group.empty()
        self.animation_group.empty()
        self.power_group.empty()
        self.start_time = pygame.time.get_ticks()
        self.boss_indicator.reset()

    def game_over(self):
        self.run = False
        self.wait = True
        self.user.level = 1

    def game_pass(self):
        self.run = False
        self.wait = True
        self.is_pass = True

        self.user.money = self.money
        if self.user.level == 3:
            if self.money > self.user.money_record:
                self.user.money_record = self.money
            self.show_ending_menu = True

        self.user.level_up()


    def play_BGM(self):
        pygame.mixer.init()
        pygame.mixer.music.load("Sound/bg_music.mp3")
        pygame.mixer.music.set_volume(0.7)
        pygame.mixer.music.play(-1)
