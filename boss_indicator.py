# boss_indicator.py
import pygame

class BossIndicator(pygame.sprite.Sprite):
    def __init__(self, max_lives, size=(64, 64)):
        super().__init__()
        self.max_lives = max_lives
        self.images = [
            pygame.transform.scale(pygame.image.load("Image/boss/angry0.png"), size),
            pygame.transform.scale(pygame.image.load("Image/boss/angry1.png"), size),
            pygame.transform.scale(pygame.image.load("Image/boss/angry2.png"), size),
            pygame.transform.scale(pygame.image.load("Image/boss/angry3.png"), size)
        ]
        self.image = self.images[0]
        self.rect = self.image.get_rect(topleft=(10, 10))  # top-left corner

    def update(self, lives):
        """Set image according to remaining lives."""
        if lives <= 0:
            self.image = self.images[-1]  # keep angry3
        else:
            # Map lives -> index
            index = self.max_lives - lives
            index = max(0, min(index, len(self.images) - 1))
            self.image = self.images[index]

    def reset(self):
        self.image = self.images[0]