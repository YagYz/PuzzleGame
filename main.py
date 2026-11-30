import pygame
import sys

# Local
import level
import constants
import gameLogic
import renderer

def load_level():
    return level.parse_level(level.LEVELS[level_index])
    
def game_state_menu():
    pass

def game_state_playing(screen, walls, targets, boxes, player):
    pass



pygame.init()
screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))
pygame.display.set_caption("Puzzle Game")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 40)

level_index = 0
game_state = "menu"

walls, targets, boxes, player = load_level()

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if game_state == "playing":
                dx, dy = 0, 0
                if event.key in (pygame.K_LEFT, pygame.K_a):
                    dx = -1
                elif event.key in (pygame.K_RIGHT, pygame.K_d):
                    dx = 1
                elif event.key in (pygame.K_UP, pygame.K_w):
                    dy = -1
                elif event.key in (pygame.K_DOWN, pygame.K_s):
                    dy = 1
                elif event.key == pygame.K_r:
                    walls, targets, boxes, player = load_level()
                elif event.key == pygame.K_SPACE and gameLogic.is_level_completed(boxes, targets):
                    if level_index + 1 < len(level.LEVELS):
                        level_index += 1
                        walls, targets, boxes, player = load_level()
                    
                if dx != 0 or dy != 0:
                    player, boxes, result = gameLogic.try_move(player, boxes, walls, dx, dy)
                
    screen.fill(constants.COLOR_BG)
        
    if game_state == "playing":
        renderer.draw_walls(screen, walls)
        renderer.draw_targets(screen, targets)
        renderer.draw_boxes(screen, boxes, targets)
        renderer.draw_player(screen, player)
        
        if gameLogic.is_level_completed(boxes, targets):
            renderer.draw_win_text(screen, font)
        
    pygame.display.flip()
    clock.tick(constants.FPS)
    
pygame.quit()
sys.exit()