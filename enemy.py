import pygame
import random
from Config import *


class Enemy(pygame.sprite.Sprite):
    def __init__(self, animation, bullet_group, bullet_type="enemy1", value=100, speed_range=(2, 4)):
        super().__init__()
        self.animation = animation
        self.image = self.animation[0]

        # Spawn randomly on 4 sides
        side = random.choice(["top", "bottom", "left", "right"])
        if side == "top":
            self.rect = self.image.get_rect(center=(random.randint(0, SCREEN_WIDTH), -20))
        elif side == "bottom":
            self.rect = self.image.get_rect(center=(random.randint(0, SCREEN_WIDTH), SCREEN_HEIGHT + 20))
        elif side == "left":
            self.rect = self.image.get_rect(center=(-20, random.randint(0, SCREEN_HEIGHT)))
        else:  # right
            self.rect = self.image.get_rect(center=(SCREEN_WIDTH + 20, random.randint(0, SCREEN_HEIGHT)))

        self.bullet_group = bullet_group
        self.bullet_type = bullet_type
        self.value = value
        self.speed = random.randint(*speed_range)

        # Animation
        self.frame = 0
        self.animation_time = 0
        self.animation_delay = 50

    def move_toward_ship(self, ship_rect):
        # Vector from enemy to spaceship
        direction = pygame.Vector2(ship_rect.centerx - self.rect.centerx,
                                   ship_rect.centery - self.rect.centery)
        if direction.length() != 0:
            direction = direction.normalize()  # Normalize to length 1
        # Move enemy toward ship
        self.rect.centerx += direction.x * self.speed
        self.rect.centery += direction.y * self.speed

    def constrain_movement(self):
        # Optional: remove enemies if they go way off-screen
        if (self.rect.right < -50 or self.rect.left > SCREEN_WIDTH + 50 or
            self.rect.bottom < -50 or self.rect.top > SCREEN_HEIGHT + 50):
            self.kill()

    def update(self, ship_rect):
        # Move toward spaceship
        self.move_toward_ship(ship_rect)
        self.constrain_movement()

        # Animation
        now = pygame.time.get_ticks()
        if now - self.animation_time > self.animation_delay:
            self.frame = (self.frame + 1) % len(self.animation)
            self.image = self.animation[self.frame]
            self.animation_time = now

