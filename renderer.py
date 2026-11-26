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