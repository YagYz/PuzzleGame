import pygame

#local
import constants

def draw_walls(screen, walls):
    for x, y in walls:
            item = (constants.OFFSET_X + x * constants.TILE_SIZE, constants.OFFSET_Y + y * constants.TILE_SIZE, constants.TILE_SIZE, constants.TILE_SIZE)
            pygame.draw.rect(screen, constants.COLOR_WALL, item)

def draw_targets(screen, targets):
    for x, y in targets:
            item = (constants.OFFSET_X + x * constants.TILE_SIZE + 16, constants.OFFSET_Y + y * constants.TILE_SIZE  + 16, 32, 32)
            pygame.draw.rect(screen, constants.COLOR_TARGET, item)

def draw_boxes(screen, boxes, targets):
    for x, y in boxes:
            color = constants.COLOR_BOX_ON_TARGET if (x,y) in targets else constants.COLOR_BOX
            item = (constants.OFFSET_X + x * constants.TILE_SIZE + 4, constants.OFFSET_Y + y * constants.TILE_SIZE + 4, constants.TILE_SIZE - 8, constants.TILE_SIZE - 8)
            pygame.draw.rect(screen, color, item, border_radius=6)

def draw_player(screen, player):
    px, py = player
    player_rect = (constants.OFFSET_X + px * constants.TILE_SIZE + 8, constants.OFFSET_Y + py * constants.TILE_SIZE + 8, constants.TILE_SIZE - 16, constants.TILE_SIZE - 16)
    pygame.draw.rect(screen, constants.COLOR_PLAYER, player_rect, border_radius=8)

def draw_win_text(screen, font):
    win_text = font.render("Tebrikler! Seviye Tamamlandi (space = sonraki seviye, r = yeniden baslat)", True, constants.COLOR_TEXT)
    rect = win_text.get_rect(center=(constants.SCREEN_WIDTH//2, 80))
    screen.blit(win_text, rect)

def draw_hud(screen, font, level_step):
    step_surface = font.render(f"Hamle: {level_step}", True, constants.COLOR_TEXT)
    step_rect = step_surface.get_rect(topright=(constants.SCREEN_WIDTH - 20, 20))
    screen.blit(step_surface, step_rect)

    title_surface = font.render("Puzzle Game", True, constants.COLOR_TEXT)
    title_rect = title_surface.get_rect(topleft=(20, 20))
    screen.blit(title_surface, title_rect)

    
def draw_menu(screen, font, title, items, selected_index, total_step = 0):
    center_x = constants.SCREEN_WIDTH // 2
    
    title_surface = font.render(title, True, constants.COLOR_TEXT)
    title_rect = title_surface.get_rect(center=(center_x, 180))
    screen.blit(title_surface, title_rect)

    if title == "YOU WIN!":
        step = f"Hamle Sayisi: {total_step}"
        step_surface = font.render(step, True, constants.COLOR_TEXT)
        step_rect = step_surface.get_rect(center=(center_x,220))
        screen.blit(step_surface, step_rect)
    
    for i, item in enumerate(items):
        if i == selected_index:
            text = f"> {item}"
            color = constants.COLOR_TARGET
        else:
            text = item
            color = constants.COLOR_TEXT
            
        item_surface = font.render(text, True, color)
        item_rect = item_surface.get_rect(center=(center_x, 320 + i * 60))
        screen.blit(item_surface, item_rect)