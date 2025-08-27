import pygame
from Config import *

class InitMenu:
    def __init__(self, user):
        self.run = True
        self.image = pygame.image.load("Image/init_menu.png")
        self.image = pygame.transform.scale(self.image, (SCREEN_WIDTH, SCREEN_HEIGHT))
        self.user = user

        # Start button
        self.start_button = pygame.Rect(SCREEN_WIDTH/2-60 , 620, 120, 50)
        self.button_font = pygame.font.Font("Font/GenSenRounded2-R.ttc", size = 24)
        self.button_color = (255, 165, 0)   # orange
        self.hover_color = (205, 133, 63)  # lighter brown

    def draw(self, surface):
        surface.blit(self.image, (0, 0))
        self.draw_text(surface, f"目前分數：{str(self.user.money).zfill(6)}", 16, BLACK, False, SCREEN_WIDTH-80, SCREEN_HEIGHT-45)
        self.draw_text(surface, f"歷史紀錄：{str(self.user.money_record).zfill(6)}", 16, BLACK, False, SCREEN_WIDTH-80, SCREEN_HEIGHT-75)
        self.draw_text(surface, f"您好，我吃一點 !",36, BLACK, False,215, 245)
        self.draw_text(surface, f"-關卡 {self.user.level}-", 24, BLACK, False, SCREEN_WIDTH/2, 590)

        # Hover detection
        mouse_pos = pygame.mouse.get_pos()
        color = self.hover_color if self.start_button.collidepoint(mouse_pos) else self.button_color

        # Draw Start button
        pygame.draw.rect(surface, color, self.start_button)  # button background
        text_surf = self.button_font.render("開始遊戲", True, BLACK)
        text_rect = text_surf.get_rect(center=self.start_button.center)
        surface.blit(text_surf, text_rect)

    def draw_text(self, surface, text, size, color, bold, x, y):
        font = pygame.font.Font("Font/GenSenRounded2-R.ttc", size=size)
        text_surface = font.render(text, True, color)
        text_rect = text_surface.get_rect()
        text_rect.centerx = x
        text_rect.top = y
        surface.blit(text_surface, text_rect)

    # Call this in main loop to detect clicks
    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:  # left click
            if self.start_button.collidepoint(event.pos):
                return "START"
        elif event.type == pygame.QUIT:
            return "QUIT"
        return None
