
import pygame
from pygame.locals import *
import random

pygame.init()

# Screen setup
screen_width = 300
screen_height = 300

screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Tic Tac Toe")

line_width = 6
markers = []
clicked = False
pos = []
player = 1
winner = 0
game_over = False
game_mode = None

# Define colors
green = (0, 255, 0)
red = (255, 0, 0)
blue = (0, 0, 255)
white = (255, 255, 255)

# Define font
font = pygame.font.SysFont(None, 40)
small_font = pygame.font.SysFont(None, 30)

# Define rects
again_rect = Rect(screen_width // 2 - 80, screen_height // 2, 160, 50)
pvp_rect = Rect(screen_width // 2 - 120, 120, 240, 60)
pvc_rect = Rect(screen_width // 2 - 120, 220, 240, 60)


def draw_mode_menu():
    screen.fill(white)

    title_img = font.render("Select Game Mode", True, blue)
    screen.blit(title_img, (20, 40))

    pygame.draw.rect(screen, green, pvp_rect)
    pvp_img = small_font.render("Player vs Player", True, blue)
    screen.blit(pvp_img, (50, 140))

    pygame.draw.rect(screen, green, pvc_rect)
    pvc_img = small_font.render("Player vs Computer", True, blue)
    screen.blit(pvc_img, (35, 240))


cell_w = screen_width // 3
cell_h = screen_height // 3


def draw_gird():
    screen.fill(white)
    grid = (50, 50, 50)

    for x in range(1, 3):
        pygame.draw.line(screen, grid, (0, x * cell_h),
                         (screen_width, x * cell_h), line_width)

        pygame.draw.line(screen, grid, (x * cell_w, 0),
                         (x * cell_w, screen_height), line_width)


def reset_board():
    global markers
    markers = []

    for x in range(3):
        row = [0] * 3
        markers.append(row)


reset_board()


def draw_markers():
    x_pos = 0

    for x in markers:
        y_pos = 0

        for y in x:
            center_x = x_pos * cell_w + cell_w // 2
            center_y = y_pos * cell_h + cell_h // 2

            if y == 1:
                offset = 35
                pygame.draw.line(screen, green,
                                 (center_x - offset, center_y - offset),
                                 (center_x + offset, center_y + offset),
                                 line_width)

                pygame.draw.line(screen, green,
                                 (center_x - offset, center_y + offset),
                                 (center_x + offset, center_y - offset),
                                 line_width)

            if y == -1:
                pygame.draw.circle(screen, red,
                                   (center_x, center_y), 38, line_width)

            y_pos += 1

        x_pos += 1

#member 2
def check_winner():
    global winner, game_over

    y_pos = 0

    for x in markers:
        # Check rows
        if sum(x) == 3:
            winner = 1
            game_over = True

        if sum(x) == -3:
            winner = 2
            game_over = True

        # Check columns
        if markers[0][y_pos] + markers[1][y_pos] + markers[2][y_pos] == 3:
            winner = 1
            game_over = True

        if markers[0][y_pos] + markers[1][y_pos] + markers[2][y_pos] == -3:
            winner = 2
            game_over = True

        y_pos += 1

    # Check diagonals
    if markers[0][0] + markers[1][1] + markers[2][2] == 3 or markers[2][0] + markers[1][1] + markers[0][2] == 3:
        winner = 1
        game_over = True

    if markers[0][0] + markers[1][1] + markers[2][2] == -3 or markers[2][0] + markers[1][1] + markers[0][2] == -3:
        winner = 2
        game_over = True

    # Check for Draw
    if not game_over:
        empty_cells = False

        for row in markers:
            if 0 in row:
                empty_cells = True
                break

        if not empty_cells:
            winner = 3
            game_over = True


def computer_move():
    empty_cells = []

    for x in range(3):
        for y in range(3):
            if markers[x][y] == 0:
                empty_cells.append((x, y))

    if empty_cells:
        x, y = random.choice(empty_cells)
        markers[x][y] = -1


def draw_winners(winner):
    if winner == 3:
        win_text = "It's a Draw!"

    elif game_mode == "pvc" and winner == 2:
        win_text = "Computer wins!"

    else:
        win_text = "Player " + str(winner) + " wins!"

    win_img = font.render(win_text, True, blue)

    pygame.draw.rect(screen, green,
                     (screen_width // 2 - 110,
                      screen_height // 2 - 60, 220, 50))

    screen.blit(win_img,
                (screen_width // 2 - 100,
                 screen_height // 2 - 50))

    again_text = "Play again!"
    again_img = font.render(again_text, True, blue)

    pygame.draw.rect(screen, green, again_rect)
    screen.blit(again_img,
                (screen_width // 2 - 70,
                 screen_height // 2 + 10))

#member 3
# Main game loop
run = True

while run:

    if game_mode is None:
        draw_mode_menu()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False

            elif event.type == pygame.MOUSEBUTTONDOWN:
                pos = pygame.mouse.get_pos()

                if pvp_rect.collidepoint(pos):
                    game_mode = "pvp"

                elif pvc_rect.collidepoint(pos):
                    game_mode = "pvc"

    else:
        draw_gird()
        draw_markers()

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                run = False

            elif event.type == pygame.MOUSEBUTTONDOWN:

                pos = pygame.mouse.get_pos()

                if game_over:
                    if again_rect.collidepoint(pos):
                        reset_board()
                        pos = []
                        player = 1
                        winner = 0
                        game_over = False
                        game_mode = None

                elif player == 1 or (player == -1 and game_mode == "pvp"):

                    cell_x = pos[0] // cell_w
                    cell_y = pos[1] // cell_h

                    if 0 <= cell_x < 3 and 0 <= cell_y < 3 and markers[cell_x][cell_y] == 0:
                        markers[cell_x][cell_y] = player
                        check_winner()

                        if not game_over:
                            player *= -1

        # Computer move
        if not game_over and game_mode == "pvc" and player == -1:
            computer_move()
            check_winner()

            if not game_over:
                player *= -1

        # Game over screen
        if game_over:
            draw_winners(winner)

    pygame.display.update()

pygame.quit()
