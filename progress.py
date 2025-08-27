import pygame
from Config import *


class Progress():
    def __init__(self, x, y, time, clear_time):
        self.bar_height = 500
        self.x = (x - self.bar_height)/2
        self.y = y
        self.time = time
        self.clear_time = clear_time


    def update(self, time):
        self.time = time
        if self.time >= self.clear_time:
            self.time = self.clear_time


    def draw(self, surface):
        time = self.bar_height*(self.time/self.clear_time)
        pygame.draw.rect(surface, WHITE, (self.x, self.y, self.bar_height, 15), 0)
        pygame.draw.rect(surface, YELLOW, (self.x, self.y, time, 15), 0)
        pygame.draw.rect(surface, WHITE, (self.x, self.y, self.bar_height, 15), 2)

