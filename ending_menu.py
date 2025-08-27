import pygame
from Config import *

class EndingMenu:
    def __init__(self, user):
        self.user = user
        self.run = True
        self.image = pygame.image.load("Image/ending_menu.png")
        self.image = pygame.transform.scale(self.image, (SCREEN_WIDTH, SCREEN_HEIGHT))
        self.font = pygame.font.Font("Font/GenSenRounded2-R.ttc", 50)
        self.big_font = pygame.font.Font("Font/GenSenRounded2-R.ttc", 80)
        self.button_font = pygame.font.Font("Font/GenSenRounded2-R.ttc",30 )

        # Buttons: (rect, text)
        self.buttons = {
            "restart": pygame.Rect(100, SCREEN_HEIGHT//2 + 100, 220, 50),
            "return": pygame.Rect(SCREEN_WIDTH - 320, SCREEN_HEIGHT//2 + 100, 220, 50)
        }

    def draw(self, surface):
        surface.blit(self.image, (0, 0))
        self.draw_text(surface, f"任務完成 !", 48, BLACK, False, SCREEN_WIDTH/2, 80)
        self.draw_text(surface, f"最高紀錄：{str(self.user.money_record).zfill(6)}", 24, BLACK, False, SCREEN_WIDTH/2, SCREEN_HEIGHT-70)
        # self.draw_text(surface, f"Money:{str(self.user.money).zfill(6)}", 24, (255, 215, 0), False, SCREEN_WIDTH-120, SCREEN_HEIGHT-40)

        # Money display
        money_surf = self.font.render(f"最終得分：{self.user.money}", True, BLACK)
        money_rect = money_surf.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2 - 30))
        surface.blit(money_surf, money_rect)

        # Draw buttons
        for key, rect in self.buttons.items():
            pygame.draw.rect(surface, BLACK, rect)
            pygame.draw.rect(surface, (255, 255, 255), rect, 3)
            text = "重新遊戲" if key=="restart" else "回到起始畫面"
            text_surf = self.button_font.render(text, True, (255, 255, 255))
            text_rect = text_surf.get_rect(center=rect.center)
            surface.blit(text_surf, text_rect)

    def draw_text(self, surface, text, size, color, bold, x, y):
        font = pygame.font.Font("Font/GenSenRounded2-R.ttc", size = size )
        text_surface = font.render(text, True, color)
        text_rect = text_surface.get_rect()
        text_rect.centerx = x
        text_rect.top = y
        surface.blit(text_surface, text_rect)

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            pos = event.pos
            if self.buttons["restart"].collidepoint(pos):
                return "RESTART"
            elif self.buttons["return"].collidepoint(pos):
                return "MENU"
        elif event.type == pygame.QUIT:
            return "QUIT"
        return None
