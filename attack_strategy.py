# attack_strategy.py
import pygame
from bullet_factory import BulletFactory

BulletFactory.load_images()


class AttackStrategy:
    def __init__(self, duration=None):
        self.duration = duration  # 毫秒，None 代表永久
        self.start_time = None

    def activate(self):
        if self.duration:
            self.start_time = pygame.time.get_ticks()

    def is_expired(self):
        if self.duration is None:
            return False
        return pygame.time.get_ticks() - self.start_time >= self.duration

    def shoot(self, spaceship, direction):
        raise NotImplementedError



class NormalAttack(AttackStrategy):
    def __init__(self):
        super().__init__(duration=None)  # 永久

    def shoot(self, spaceship, direction):
        # Create bullet
        bullet = BulletFactory.create(
            "spaceship",
            spaceship.rect.centerx,
            spaceship.rect.centery,
            direction=direction
        )

        # Assign the bullet’s image (single-frame only now)
        bullet.set_image(BulletFactory.bullet_images["spaceship"], size=(70, 70))

        # Add to group
        spaceship.bullet_group.add(bullet)

        # Play sound
        spaceship.shoot_sound.play()



class DoubleAttack(AttackStrategy):
    def __init__(self):
        super().__init__(duration=3000)

    def shoot(self, spaceship, direction):
        bullet1 = BulletFactory.create("spaceship-double",
                                       spaceship.rect.centerx,
                                       spaceship.rect.centery,
                                       direction=direction.rotate(-5))
        bullet2 = BulletFactory.create("spaceship-double",
                                       spaceship.rect.centerx,
                                       spaceship.rect.centery,
                                       direction=direction.rotate(5))
        spaceship.bullet_group.add(bullet1, bullet2)
        spaceship.shoot_sound.play()



class TripleAttack(AttackStrategy):
    def __init__(self):
        super().__init__(duration=5000)

    def shoot(self, spaceship, direction):
        bullet_center = BulletFactory.create("spaceship-triple",
                                             spaceship.rect.centerx,
                                             spaceship.rect.centery,
                                             direction=direction)
        bullet_left = BulletFactory.create("spaceship-triple",
                                           spaceship.rect.centerx,
                                           spaceship.rect.centery,
                                           direction=direction.rotate(-10))
        bullet_right = BulletFactory.create("spaceship-triple",
                                            spaceship.rect.centerx,
                                            spaceship.rect.centery,
                                            direction=direction.rotate(10))
        spaceship.bullet_group.add(bullet_center, bullet_left, bullet_right)
        spaceship.shoot_sound.play()

