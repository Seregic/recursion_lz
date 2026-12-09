def find_path(maze, s, e, vis=None):
    # Проверка на пустой лабиринт
    if len(maze)==0 or len(maze[0])==0:
        return None
    rows, cols = len(maze), len(maze[0])
    r = s[0]
    c = s[1]
    # Инициализация множества посещённых клеток при первом вызове
    if vis is None:
        vis = set()
    # Проверка выхода за границы, попадания в стену (1) или повторного посещения
    if (
        r < 0 or r >= rows
        or c < 0 or c >= cols
        or maze[r][c] == 1
        or s in vis
    ):
        return None
    # Базовый случай: достигли конечной точки
    if s == e:
        return [s]
    # Помечаем текущую клетку как посещённую
    vis.add(s)
    # Проверяем 4 направления без цикла: вниз, вправо, вверх, влево
    path = find_path(maze, (r + 1, c), e, vis)
    if path is not None:
        return [s] + path
    path = find_path(maze, (r, c + 1), e, vis)
    if path is not None:
        return [s] + path
    path = find_path(maze, (r - 1, c), e, vis)
    if path is not None:
        return [s] + path
    path = find_path(maze, (r, c - 1), e, vis)
    if path is not None:
        return [s] + path
    # Если ни одно направление не привело к выходу
    return None
maze = [
    [0, 0, 1, 0, 0],
    [1, 0, 1, 1, 0],
    [0, 0, 0, 0, 0],
    [1, 1, 1, 1, 0],
    [0, 0, 0, 1, 0]
]
exit_path = find_path(maze, (0, 0), (4, 4))
print("Найденный путь:", exit_path)
