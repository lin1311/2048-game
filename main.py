import os
import random
import pygame
import sys
from logics import *
from database import *
import json
import os

def draw_best_score():
    best_score_font = pygame.font.SysFont('Arial Rounded MT Bold', 30)
    score_font = pygame.font.SysFont('Arial Rounded MT Bold', 24)  #
    header = best_score_font.render('Best try: ', True, dark_text_color)
    value  = score_font.render(f'{best_score_value}', True, dark_text_color)
    window.blit(header, (250, 20))
    window.blit(value,  (370, 23))

def draw_interface (score_value): #отрисовка интерфейса
    window.fill(background_color)
    pygame.draw.rect(window, header_color, title_field)  # рисуем меню
    cells_font = pygame.font.SysFont('Arial Rounded MT Bold', 70)
    score_font = pygame.font.SysFont('Arial Rounded MT Bold', 48)
    text_score = score_font.render('Score: ', True, dark_text_color)
    text_score_value = score_font.render(f'{score_value}', True, dark_text_color)
    window.blit(text_score, (20, 60))
    window.blit(text_score_value, (175, 60))
    draw_best_score()
    for row in range(blocks_in_row):  # рисуем игровое поле
        for column in range(blocks_in_row):
            block_value = grid[row][column]
            text = cells_font.render(f'{block_value}', True, dark_text_color)
            w = column * block_size + (column + 1) * margin
            h = row * block_size + (row + 1) * margin + menu_field
            pygame.draw.rect(window, cells_colors[block_value], (w, h, block_size, block_size))
            if block_value != 0:
                font_width, font_height = text.get_size()  # находим ширину и высоту текста в плитке
                text_x = w + (block_size - font_width) / 2  # находим координаты текста по х
                text_y = h + (block_size - font_height) / 2  # находим координаты текста по у
                window.blit(text, (text_x, text_y))

def draw_game_over_window():
    global grid, score_value, best_score_value
    font = pygame.font.SysFont('Arial Rounded MT Bold', 70)
    text_game_over = font.render('Game over!', True, white)
    text_game_score = font.render(f'Your score: {score_value}', True, white)
    # подложка оверлея
    overlay = pygame.Surface((window_width, window_height), pygame.SRCALPHA)
    overlay.fill((0, 0, 0, 160))
    window.blit(overlay, (0, 0))
    insert_result(score_value)
    best_score_value = get_best_score()
    make_desicion = False
    if score_value > best_score_value:
        text = f'Your best try: {score_value}'
    else:
        text = f'Your best try: {best_score_value}'
    text_best_try = font.render(text, True, white)
    while not make_desicion:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit(0)
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE or event.key == pygame.K_RETURN:
                    pygame.event.clear()
                    make_desicion = True
                elif event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit(0)


        window.blit(text_game_over, ((window_width - text_game_over.get_width() ) // 2, (menu_field + margin * 2 + block_size)))
        window.blit(text_game_score, ((window_width - text_game_score.get_width() ) // 2, (menu_field + margin * 2 + block_size + 60)))
        window.blit(text_best_try,((window_width - text_best_try.get_width()) // 2, (menu_field + margin * 2 + block_size + 120)))
        pygame.display.update()

def save_game():
    data = {
        'score': score_value,
        'grid': grid
    }
    with open('data.txt','w') as outfile:
        json.dump(data, outfile)

menu_field = 150
window_width = 560
window_height = window_width + menu_field
blocks_in_row = 4
margin = 9
block_size = (window_width - (blocks_in_row + 1) * margin) / blocks_in_row
title_field = pygame.Rect(0,0, window_width, menu_field)

def main_const():
    global grid, score_value
    grid = [
        [0, 0, 0, 0],
        [0, 0, 0, 0],
        [0, 0, 0, 0],
        [0, 0, 0, 0],
    ]

    empty_grid_numbers = get_empty_grid_numbers(grid)  # находим пустые клетки
    random.shuffle(empty_grid_numbers)  # перемешиваем номера пустых плиток на поле
    random_number1 = empty_grid_numbers.pop()  # номер 1ой ячейки, которая будет заполняться
    random_number2 = empty_grid_numbers.pop()  # номер 2ой ячейки, которая будет заполняться
    x1, y1 = get_index_from_number(random_number1, blocks_in_row)  # координаты ячейки, которая будет заполняться
    x2, y2 = get_index_from_number(random_number2, blocks_in_row)  # координаты ячейки, которая будет заполняться
    insert_digit_in_grid(grid, x1, y1)
    insert_digit_in_grid(grid, x2, y2)

    score_value = 0


#СОЗДАЕМ ВИЗУАЛ
white = (255, 255, 255)
dark_text_color = (58, 58, 58)
background_color = (205, 193, 180)
header_color = (236, 228, 218)

cells_colors = {
    0: (149, 145, 140),
    2: (241, 227, 207),
    4: (229, 208, 180),
    8: (216, 189, 153),
    16: (190, 160, 118),
    32: (151, 119, 75),
    64: (111, 78, 31),
    128: (201, 204, 208),
    256: (160, 181, 209),
    512: (121, 152, 191),
    1024: (84, 115, 154),
    2048: (47, 79, 116),
}

grid = None
score_value = None

path_to_savings = os.getcwd()
if 'data.txt' in os.listdir(): #считываем файл с сохранением прогресса
    with open('data.txt') as file:
        data = json.load(file)
        grid = data['grid']
        score_value = data['score']
    full_path_to_savings = os.path.join(path_to_savings, 'data.txt')
    os.remove(full_path_to_savings) #удаляем файл
else:
    main_const()

best_score_value = get_best_score()

pygame.init() #иницилизация компонентов
window = pygame.display.set_mode((window_width, window_height))
pygame.display.set_caption('2048') #заголовок

draw_interface(score_value)
pygame.display.update()

def game_loop():
    global score_value, grid
    is_grid_move = False
    while is_empty_in_grid(grid) or can_move(grid):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                save_game()
                pygame.quit()
                sys.exit(0)
            elif event.type == pygame.KEYDOWN:
                score_delta = 0
                if event.key == pygame.K_LEFT:  # проверяем нажатую клавишу
                    grid, score_delta, is_grid_move = move_to_left(grid)
                elif event.key == pygame.K_RIGHT:  # проверяем нажатую клавишу
                    grid, score_delta, is_grid_move = move_to_right(grid)
                elif event.key == pygame.K_UP:  # проверяем нажатую клавишу
                    grid, score_delta, is_grid_move = move_to_top(grid)
                elif event.key == pygame.K_DOWN:  # проверяем нажатую клавишу
                    grid, score_delta, is_grid_move = move_to_bottom(grid)
                score_value += score_delta
                # input()  # ждем команду от игрока
                if is_empty_in_grid(grid) and is_grid_move:
                    empty_grid_numbers = get_empty_grid_numbers(grid)  # находим пустые клетки
                    random.shuffle(empty_grid_numbers)  # перемешиваем номера пустых плиток на поле
                    random_number = empty_grid_numbers.pop()  # номер ячейки, которая будет заполняться
                    x, y = get_index_from_number(random_number, blocks_in_row)  # координаты ячейки, которая будет заполняться
                    insert_digit_in_grid(grid, x, y)
                    is_grid_move = False
                draw_interface(score_value)
                pygame.display.update()
while True:
    game_loop()
    draw_game_over_window()
    main_const()
    draw_interface(score_value)
    pygame.display.update()