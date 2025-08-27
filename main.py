import pygame, sys
from Config import *
from user import User
from init_menu import InitMenu
from game_model import GameModel
from game_view import GameView
from game_controller import GameController

pygame.init()
pygame.font.init()

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Game!!")
clock = pygame.time.Clock()

user = User()
init_menu = InitMenu(user)

# 初始化第一關
model = GameModel(user)
view = GameView()
controller = GameController(user, model, view)
model.play_BGM()

ending_menu = None  # initialize before loop
running = True

while running:
    events = pygame.event.get()
    keys = pygame.key.get_pressed()

    # 1️⃣ Init menu
    if init_menu.run:
        for event in events:
            result = init_menu.handle_event(event)
            if result == "START":
                init_menu.run = False
                controller.create_new_game()
                controller.start_game()
            elif result == "QUIT":
                user.save_data()
                running = False
        
        init_menu.draw(screen)

    # 2️⃣ Ending menu
    elif ending_menu and ending_menu.run:
        screen.fill((0, 0, 0))
        ending_menu.draw(screen)
        for event in events:
            result = ending_menu.handle_event(event)
            if result == "RESTART":
                # restart game from level 1
                user.level = 1
                user.money = 0
                user.save_data()
                controller.create_new_game()
                controller.start_game()
                ending_menu.run = False
            elif result == "MENU":
                # return to init menu without clearing money yet
                ending_menu.run = False
                init_menu.run = True
            elif result == "QUIT":
                user.save_data()
                running = False

    # 3️⃣ Game running
    else:
        result = controller.handle_events(events, keys)
        if result == "QUIT":
            running = False
        if result == "MENU":
            init_menu.run = True

        controller.update()
        controller.draw(screen)

        # check if ending menu should appear
        if getattr(controller.model, "show_ending_menu", False):
            from ending_menu import EndingMenu
            ending_menu = EndingMenu(user)
            controller.model.show_ending_menu = False

    pygame.display.update()
    clock.tick(FPS)

pygame.quit()
sys.exit()
