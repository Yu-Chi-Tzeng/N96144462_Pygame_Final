import pygame
from Config import *
from attack_strategy import NormalAttack, DoubleAttack, TripleAttack


spaceship_images = {
    "normal": pygame.transform.scale(
    pygame.image.load("Image/spaceship.png"), (60, 60))
    }


ATTACK_STRATEGY_MAP = {
    "normal": lambda: (NormalAttack(), spaceship_images["normal"])
}


class Spaceship(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = spaceship_images["normal"]
        self.rect = self.image.get_rect(center=(SCREEN_WIDTH/2, SCREEN_HEIGHT/2))
        self.lives = 4
        self.max_lives = 4
        self.speed = 10
        self.attack_strategy = NormalAttack()
        self.bullet_group = pygame.sprite.Group()
        self.bullet_ready = True
        self.bullet_time = 0
        self.bullet_delay = 400
        self.shoot_sound = pygame.mixer.Sound("Sound/shoot0.mp3")
        self.angle = 0

    def get_user_input(self):
        mouse_pressed = pygame.mouse.get_pressed()

        if mouse_pressed[0] and self.bullet_ready:
            self.bullet_ready = False
            self.shoot()
            self.bullet_time = pygame.time.get_ticks()
            
    def rotate_towards_mouse(self):
        mouse_x, mouse_y = pygame.mouse.get_pos()
        
        # Get direction vector from spaceship to mouse
        dx, dy = mouse_x - self.rect.centerx, mouse_y - self.rect.centery
        
        # Calculate angle (pygame uses degrees)
        self.angle = pygame.math.Vector2(dx, dy).angle_to((-1, 0))  # face upward by default
        
        # Rotate the image
        original_image = spaceship_images["normal"]  # or self.image if you want current strategy image
        self.image = pygame.transform.rotate(original_image, self.angle)
        
        # Keep the rect centered
        self.rect = self.image.get_rect(center=self.rect.center)

    def shoot(self):
        direction = pygame.math.Vector2(-1, 0).rotate(-self.angle)
        self.attack_strategy.shoot(self, direction)


    def constrain_movement(self):
        if self.rect.right > SCREEN_WIDTH+30:
            self.rect.right = SCREEN_WIDTH+30
        if self.rect.left < -30:
            self.rect.left = -30
        if self.rect.top < 0:
            self.rect.top = 0
        if self.rect.bottom > SCREEN_HEIGHT:
            self.rect.bottom = SCREEN_HEIGHT

    def recharge_bullet(self):
        if not self.bullet_ready:
            now = pygame.time.get_ticks()
            if now - self.bullet_time >= self.bullet_delay:
                self.bullet_ready = True

    def apply_power(self, power):
        if power.type == "heal":
            self.lives = min(self.lives + 1, self.max_lives)
            return
        
        if power.type in ATTACK_STRATEGY_MAP:
            strategy, img = ATTACK_STRATEGY_MAP[power.type]()
            self.attack_strategy = strategy
            self.attack_strategy.activate()
            self.change_image(img)

    def check_status(self):
        if self.attack_strategy.is_expired():
            self.attack_strategy = NormalAttack()
            self.change_image(spaceship_images["normal"])

    def update(self):
        self.rotate_towards_mouse()
        self.get_user_input()
        self.constrain_movement()
        self.bullet_group.update()
        self.recharge_bullet()
        self.check_status()

    def reset(self):
        self.rect = self.image.get_rect(center=(SCREEN_WIDTH/2, SCREEN_HEIGHT/2))
        self.lives = self.max_lives
        self.bullet_group.empty()
        self.attack_strategy = NormalAttack()
        self.change_image(spaceship_images["normal"])


    def change_image(self, new_image):
        self.image = new_image


