def find_path(maze, s, e, vis=0):
    #проверка на пустое
    if len(maze)==0 or len(maze[0])==0:
        return 0
    rows = len(maze)
    cols = len(maze[0])
    r = s[0]
    c = s[1]
    #вводим множество посещённых клеток при первом проходе
    if vis == 0:
        vis = set()
    #проверка выхода за границы, попадания в стену или повторного посещения
    if (r < 0 or r >= rows or c < 0 or c >= cols or maze[r][c] == 1 or s in vis):
        return 0
    #если достигли конечной точки
    if s == e:
        return [s]
    #помечаем текущую клетку как посещённую
    vis.add(s)
    #проверяем все направления
    path = find_path(maze, (r + 1, c), e, vis)
    if path != 0:
        return [s] + path
    path = find_path(maze, (r, c + 1), e, vis)
    if path != 0:
        return [s] + path
    path = find_path(maze, (r - 1, c), e, vis)
    if path != 0:
        return [s] + path
    path = find_path(maze, (r, c - 1), e, vis)
    if path != 0:
        return [s] + path
    #если ни одно направление неправильно
    return 0
maze = [
    [0, 0, 1, 0, 0],
    [1, 0, 1, 1, 0],
    [0, 0, 0, 0, 0],
    [1, 1, 1, 1, 0],
    [0, 0, 0, 1, 0]
]
print(find_path(maze, (0, 0), (4, 4)))

