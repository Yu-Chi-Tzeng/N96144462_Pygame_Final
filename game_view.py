import pygame
from Config import *
from boss_indicator import BossIndicator


class GameView:

    def draw(self, model, surface):
        model.background.draw(surface)
        model.spaceship_group.draw(surface)
        model.spaceship_group.sprite.bullet_group.draw(surface)
        model.enemy_group.draw(surface)
        model.enemy_bullet_group.draw(surface)
        model.animation_group.draw(surface)
        model.power_group.draw(surface)
        model.progress.draw(surface)

        # Text & Money & Lives
        if not model.run:
            if model.is_pass:
                self.draw_text(surface, "來福超棒 !", 48, BLACK, False, SCREEN_WIDTH/2, SCREEN_HEIGHT/2-150)
                self.draw_text(surface, "前進下一關            回到主畫面", 28, BLACK, False, SCREEN_WIDTH/2-20, SCREEN_HEIGHT/2+50)
            else:
                self.draw_text(surface, "你被開除了 !", 48, RED, False, SCREEN_WIDTH/2-10, SCREEN_HEIGHT/2-150)
                self.draw_text(surface, "重新遊戲            回到主畫面", 28, BLACK, False, SCREEN_WIDTH/2, SCREEN_HEIGHT/2+50)
            self.draw_text(surface, "[Space]                     [Esc]", 26, BLACK, False, SCREEN_WIDTH/2-20, SCREEN_HEIGHT/2+100)

        self.draw_text(surface, "Money", 24, BLACK, False, 50, SCREEN_HEIGHT-65)
        self.draw_text(surface, f"{str(model.money).zfill(6)}", 24, BLACK, False, 50, SCREEN_HEIGHT-40)
        # self.draw_text(surface, f"Level {model.user.level}", 24, BLACK, False, SCREEN_WIDTH-65, 0)
        surface.blit(model.boss_indicator.image, model.boss_indicator.rect)
        
        # Draw weapon HUD icons (Q & W)
        model.draw_hud(surface)

    def draw_text(self, surface, text, size, color, bold, x, y):
        font = pygame.font.Font("Font/GenSenRounded2-R.ttc", size )
        text_surface = font.render(text, True, color)
        text_rect = text_surface.get_rect()
        text_rect.centerx = x
        text_rect.top = y
        surface.blit(text_surface, text_rect)

