import pygame
from enemy import Enemy


class EnemyFactory:
    enemy_images = {}

    @staticmethod
    def load_images():
        EnemyFactory.enemy_images = {
            "enemy1": [pygame.transform.scale(
                pygame.image.load(f"Image/enemy/enemy1/enemy{i}.png"), (50, 50)) for i in range(5)],
            "enemy2": [pygame.transform.scale(
                pygame.image.load(f"Image/enemy/enemy2/enemy{i}.png"), (50, 50)) for i in range(5)],
            "enemy3": [pygame.transform.scale(
                pygame.image.load(f"Image/enemy/enemy3/enemy{i}.png"), (50, 50)) for i in range(5)],
            "enemy4": [pygame.transform.scale(
                pygame.image.load(f"Image/enemy/enemy4/enemy{i}.png"), (50, 50)) for i in range(5)],
            "enemy5": [pygame.transform.scale(
                pygame.image.load(f"Image/enemy/enemy5/enemy{i}.png"), (50, 50)) for i in range(5)],
            "enemy6": [pygame.transform.scale(
                pygame.image.load(f"Image/enemy/enemy6/enemy{i}.png"), (50, 50)) for i in range(5)],
        }

    @staticmethod
    def create(enemy_type, bullet_group):
        """Spawn enemy randomly from 4 sides."""
        if enemy_type == "enemy1":
            return Enemy(animation=EnemyFactory.enemy_images[enemy_type],
                         bullet_group=bullet_group,
                         bullet_type=enemy_type,
                         value=100,
                         speed_range=(2, 3))
        elif enemy_type == "enemy2":
            return Enemy(animation=EnemyFactory.enemy_images[enemy_type],
                         bullet_group=bullet_group,
                         bullet_type=enemy_type,
                         value=200,
                         speed_range=(3, 5))
        elif enemy_type == "enemy3":
            return Enemy(animation=EnemyFactory.enemy_images[enemy_type],
                         bullet_group=bullet_group,
                         bullet_type=enemy_type,
                         value=200,
                         speed_range=(3, 5))
        elif enemy_type == "enemy4":
            return Enemy(animation=EnemyFactory.enemy_images[enemy_type],
                         bullet_group=bullet_group,
                         bullet_type=enemy_type,
                         value=200,
                         speed_range=(3, 5))
        elif enemy_type == "enemy5":
            return Enemy(animation=EnemyFactory.enemy_images[enemy_type],
                         bullet_group=bullet_group,
                         bullet_type=enemy_type,
                         value=200,
                         speed_range=(3, 5))
        elif enemy_type == "enemy6":
            return Enemy(animation=EnemyFactory.enemy_images[enemy_type],
                         bullet_group=bullet_group,
                         bullet_type=enemy_type,
                         value=200,
                         speed_range=(3, 5))
        