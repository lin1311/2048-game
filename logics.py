import random
import copy

def print_grid(grid):
    for row in grid:
        print(*row) #вывод строк с "распаковкой" массива

def get_number_from_index (i, j, n): #выясняем номер плитки на поле
    return i * n + j + 1

def get_index_from_number (num, n): #выясняем координаты плитки на поле
    num -= 1
    x, y = num//n, num%n
    return x,y

def is_empty_in_grid (grid): #выясняем, есть ли свободные плитки
    for row in grid:
        if 0 in row:
            return True
    return False

def insert_digit_in_grid (grid, x, y): #кладем в массив 2 или 4
    if random.random() <= 0.1:
        grid[x][y] = 4
    else:
        grid[x][y] = 2
    return grid

def get_empty_grid_numbers (grid): #узнаем номер пустых плиток на поле
    empty_grid = []
    n = len(grid)
    for i in range (n): #проход по строкам
        for j in range(n): #проход по столбцам внутри строки
            if grid [i][j] == 0:
                num = get_number_from_index (i, j, n)
                empty_grid.append(num)
    return empty_grid

def move_to_left (grid):
    #сохраняем первоначальное значение массива
    origin_grid = copy.deepcopy(grid)
    score_delta = 0
    for row in grid:
        while 0 in row:
            row.remove(0)
        while len(row) != len(grid):
            row.append(0) #добавили 0 в конец
    for i in range (len(grid)): #проходимся по рядам
        for j in range(len(grid) - 1):  # проходимся по столбцам (-1 т.к. справа нет соседа)
            if grid[i][j] == grid[i][j + 1] and grid[i][j] != 0: #проверяем можно ли сложить плитки
                grid[i][j] *= 2
                score_delta += grid[i][j]
                grid[i].pop(j+1)
                grid[i].append(0)
    return grid, score_delta, not (origin_grid == grid)

def move_to_right(grid):
    origin_grid = copy.deepcopy(grid)
    score_delta = 0
    for row in grid:
        while 0 in row:
            row.remove(0)
        while len(row) != len(grid):
            row.insert(0, 0) #добавили 0 в начало
    for i in range (len(grid)): #проходимся по рядам
        for j in range(len(grid) - 1, 0, -1):  # проходимся по столбцам справа налево
            if grid[i][j] == grid[i][j - 1] and grid[i][j] != 0: #проверяем можно ли сложить плитки
                grid[i][j] *= 2
                score_delta += grid[i][j]
                grid[i].pop(j-1)
                grid[i].insert(0, 0)
    return grid, score_delta, not (origin_grid == grid)

def move_to_top(grid):
    origin_grid = copy.deepcopy(grid)
    score_delta = 0
    for j in range(len(grid)): # проходим по каждому столбцу
        column = []
        for i in range (len(grid)):
            if grid [i][j] != 0:
                column.append(grid[i][j]) #превращаем колонку в строку (от верхнего элемента к нижнему без 0)
        while len(column) != len(grid):
            column.append(0) #добавляем 0 в преобразованную строку
        for i in range (len(grid) - 1):
            if column[i] == column[i + 1] and column[i] != 0:
                column[i] *= 2
                score_delta += column[i]
                column.pop(i+1)
                column.append(0)
        for i in range (len(grid)):
            grid[i][j] = column[i]
    return grid, score_delta, not (origin_grid == grid)

def move_to_bottom(grid):
    origin_grid = copy.deepcopy(grid)
    score_delta = 0
    for j in range(len(grid)): # проходим по каждому столбцу
        column = []
        for i in range (len(grid)):
            if grid [i][j] != 0:
                column.append(grid[i][j]) #превращаем колонку в строку (от верхнего элемента к нижнему без 0)
        while len(column) != len(grid):
            column.insert(0, 0) #добавляем 0 в преобразованную строку
        for i in range (len(grid) - 1, 0, -1):
            if column[i] == column[i - 1] and column[i] != 0:
                column[i] *= 2
                score_delta += column[i]
                column.pop(i-1)
                column.insert(0, 0)
        for i in range (len(grid)):
            grid[i][j] = column[i]
    return grid, score_delta, not (origin_grid == grid)

def can_move(grid): #проверяем есть ли ходы при заполненном поле
    for i in range(len(grid) - 1): #на 1 меньше т к обращаемся к соседям
        for j in range(len(grid) - 1):
            if grid[i][j] == grid[i][j + 1] or grid[i][j] == grid [i + 1][j]:
                return True
    return grid[3][3] == grid [2][3] or grid[3][3] == grid [3][2]