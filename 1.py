def find_path(maze, start, end, visited=None):
    # Проверка на пустой лабиринт
    if not maze or not maze[0]:
        return None
    rows, cols = len(maze), len(maze[0])
    r, c = start
    # Инициализация множества посещённых клеток при первом вызове
    if visited is None:
        visited = set()
    # Проверка выхода за границы, попадания в стену (1) или повторного посещения
    if (
        r < 0 or r >= rows
        or c < 0 or c >= cols
        or maze[r][c] == 1
        or start in visited
    ):
        return None
    # Базовый случай: достигли конечной точки
    if start == end:
        return [start]
    # Помечаем текущую клетку как посещённую
    visited.add(start)
    # Проверяем 4 направления: вниз, вправо, вверх, влево
    for dr, dc in [(1, 0), (0, 1), (-1, 0), (0, -1)]:
        next_cell = (r + dr, c + dc)
        path = find_path(maze, next_cell, end, visited)
        if path is not None:
            return [start] + path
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
