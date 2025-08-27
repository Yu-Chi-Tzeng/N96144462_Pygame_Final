import pygame
from bullet import Bullet
from BulletConfig import BULLET_CONFIG

class BulletFactory:
    bullet_images = {}

    @staticmethod
    def load_images():
        BulletFactory.bullet_images = {
            "spaceship": pygame.transform.scale(
                pygame.image.load(f"Image/bullet/spaceship_bullet/bullet0.png"), (70, 70))
        }

    @staticmethod
    def create(bullet_type, x, y, direction=None, speed_override=None):
        """Create a bullet that moves along a direction vector."""
        cfg = BULLET_CONFIG[bullet_type]

        # Default speed
        speed = speed_override if speed_override is not None else cfg.get("speed", 3)

        # Default direction = straight up
        if direction is None:
            direction = pygame.Vector2(0, -1)

        # Create bullet
        bullet = Bullet(x, y, direction, speed, cfg["damage"])

        # Assign image(s)
        bullet.set_image(BulletFactory.bullet_images[bullet_type])
        bullet.is_animation = False

        return bullet
