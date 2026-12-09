import pygame
import sys
import os

# Local
import level
import constants
import gameLogic
import renderer

def load_level():
    return level.parse_level(level.LEVELS[level_index])

def resource_path(relative_path):
    if hasattr(sys, "_MEIPASS"):
        base_path = sys._MEIPASS
    else:
        base_path = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(base_path, relative_path)
    
def game_state_menu():
    pass

def game_state_playing(screen, walls, targets, boxes, player):
    pass

game_name = "Puzzle Game"
level_index = 0
game_state = "main_menu"
main_menu_items = ["Start", "Exit"]
pause_menu_items = ["Resume", "Restart", "Main Menu", "Exit"]
victory_menu_items = ["Play Again", "Main Menu", "Exit"]
selected_index = 0
total_step = 0
level_step = 0

pygame.init()
screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))
pygame.display.set_caption(game_name)
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 40)

blocked_sound = pygame.mixer.Sound(resource_path("sounds/blocked.wav"))
level_win_sound = pygame.mixer.Sound(resource_path("sounds/level_win.wav"))
menu_confirm_sound = pygame.mixer.Sound(resource_path("sounds/menu_confirm.wav"))
menu_move_sound = pygame.mixer.Sound(resource_path("sounds/menu_move.wav"))
move_sound = pygame.mixer.Sound(resource_path("sounds/move.wav"))
push_sound = pygame.mixer.Sound(resource_path("sounds/push.wav"))
victory_sound = pygame.mixer.Sound(resource_path("sounds/victory.wav"))

walls, targets, boxes, player = load_level()

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if game_state == "main_menu":
                if event.key in (pygame.K_UP, pygame.K_w):
                    selected_index = (selected_index - 1) % len(main_menu_items)
                    menu_move_sound.play()
                elif event.key in (pygame.K_DOWN, pygame.K_s):
                    selected_index = (selected_index + 1) % len(main_menu_items)
                    menu_move_sound.play()
                elif event.key in (pygame.K_RETURN, pygame.K_SPACE):
                    menu_confirm_sound.play()
                    if selected_index == 0:
                        level_index = 0
                        total_step = 0
                        level_step = 0
                        walls, targets, boxes, player = load_level()
                        game_state = "playing"
                    if selected_index == 1:
                        running = False
                elif event.key == pygame.K_ESCAPE:
                    running = False
                    
                    
            elif game_state == "playing":
                dx, dy = 0, 0
                if event.key in (pygame.K_LEFT, pygame.K_a):
                    dx = -1
                elif event.key in (pygame.K_RIGHT, pygame.K_d):
                    dx = 1
                elif event.key in (pygame.K_UP, pygame.K_w):
                    dy = -1
                elif event.key in (pygame.K_DOWN, pygame.K_s):
                    dy = 1
                elif event.key == pygame.K_ESCAPE:
                    game_state = "paused"
                    selected_index = 0
                elif event.key == pygame.K_r:
                    level_step = 0
                    walls, targets, boxes, player = load_level()
                elif event.key == pygame.K_SPACE and gameLogic.is_level_completed(boxes, targets):
                    if level_index + 1 < len(level.LEVELS):
                        level_index += 1
                        total_step += level_step
                        level_step = 0
                        level_win_sound.play()
                        walls, targets, boxes, player = load_level()
                    else:
                        selected_index = 0
                        total_step += level_step
                        level_step = 0
                        victory_sound.play()
                        game_state = "victory"
                    
                if dx != 0 or dy != 0:
                    player, boxes, result = gameLogic.try_move(player, boxes, walls, dx, dy)
                    if result == "moved":
                        level_step += 1
                        move_sound.play()
                    elif result == "pushed":
                        level_step += 1
                        push_sound.play()
                    elif result == "blocked":
                        blocked_sound.play()

            
            elif game_state == "paused":
                if event.key == pygame.K_ESCAPE:
                    game_state = "playing"
                elif event.key in (pygame.K_UP, pygame.K_w):
                    selected_index = (selected_index - 1) % len(pause_menu_items)
                    menu_move_sound.play()
                elif event.key in (pygame.K_DOWN, pygame.K_s):
                    selected_index = (selected_index + 1) % len(pause_menu_items)
                    menu_move_sound.play()
                elif event.key in (pygame.K_RETURN, pygame.K_SPACE):
                    menu_confirm_sound.play()
                    if selected_index == 0:
                        game_state = "playing"
                    elif selected_index == 1:
                        level_step = 0
                        walls, targets, boxes, player = load_level()
                        game_state = "playing"
                    elif selected_index == 2:
                        selected_index = 0
                        game_state = "main_menu"
                    elif selected_index == 3:
                        running = False
                        
            elif game_state == "victory":
                if event.key in (pygame.K_UP, pygame.K_w):
                    selected_index = (selected_index - 1) % len(victory_menu_items)
                    menu_move_sound.play()
                elif event.key in (pygame.K_DOWN, pygame.K_s):
                    selected_index = (selected_index + 1) % len(victory_menu_items)
                    menu_move_sound.play()
                elif event.key in (pygame.K_RETURN, pygame.K_SPACE):
                    menu_confirm_sound.play()
                    if selected_index == 0:
                        level_index = 0
                        total_step = 0
                        walls, targets, boxes, player = load_level()
                        game_state = "playing"
                    elif selected_index == 1:
                        selected_index = 0
                        game_state = "main_menu"
                    elif selected_index == 2:
                        running = False
            
    screen.fill(constants.COLOR_BG)
        
    if game_state == "playing":
        renderer.draw_walls(screen, walls)
        renderer.draw_targets(screen, targets)
        renderer.draw_boxes(screen, boxes, targets)
        renderer.draw_player(screen, player)
        renderer.draw_hud(screen, font, level_step)
        
        if gameLogic.is_level_completed(boxes, targets):
            renderer.draw_win_text(screen, font)
    
    
    elif game_state == "main_menu":
        renderer.draw_menu(screen, font, game_name, main_menu_items, selected_index)
    
    
    elif game_state == "paused":
        renderer.draw_menu(screen, font, "PAUSED", pause_menu_items, selected_index)
        
    elif game_state == "victory":
        renderer.draw_menu(screen, font, "YOU WIN!", victory_menu_items, selected_index, total_step)
        
    pygame.display.flip()
    clock.tick(constants.FPS)
    
pygame.quit()
sys.exit()