import pygame
from Config import *

class Bullet(pygame.sprite.Sprite):
    def __init__(self, x, y, direction, speed=1, damage=10):
        super().__init__()
        self.image = None     # you’ll assign sprite image from BulletFactory
        self.rect = None      # rect will be set when image is loaded

        # Movement
        self.pos = pygame.math.Vector2(x, y)
        self.direction = direction.normalize() if direction.length() != 0 else pygame.Vector2(-1, 0)
        self.speed = speed
        self.damage = damage

        # Animation
        self.frame = 0
        self.animation_time = 0
        self.animation_delay = 50
        self.is_animation = False
        self.animation = []

    def set_image(self, image, size=None):
        """Assigns the bullet sprite image and initializes rect."""
        if size:  # scale if size is provided
            image = pygame.transform.scale(image, size)

        self.image = image
        self.rect = self.image.get_rect(center=(self.pos.x, self.pos.y))

    def update(self):
        # Move bullet along its direction vector
        self.pos += self.direction * self.speed
        self.rect.center = self.pos

        # Remove bullet if offscreen
        if (self.rect.right < -15 or self.rect.left > SCREEN_WIDTH + 15 or
            self.rect.bottom < -15 or self.rect.top > SCREEN_HEIGHT + 15):
            self.kill()

        # Handle animation if enabled
        if self.is_animation and self.animation:
            now = pygame.time.get_ticks()
            if now - self.animation_time > self.animation_delay:
                self.frame = (self.frame + 1) % len(self.animation)
                self.image = self.animation[self.frame]
                self.animation_time = now
