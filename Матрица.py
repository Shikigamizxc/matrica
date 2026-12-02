def find_saddle_points(matrix):
    if not matrix or not matrix[0]:
        return []

    n = len(matrix)
    row_mins = [min(row) for row in matrix]
    col_maxs = [max(matrix[i][j] for i in range(n)) for j in range(n)]

    saddle_points = []
    for i in range(n):
        for j in range(n):
            if matrix[i][j] == row_mins[i] and matrix[i][j] == col_maxs[j]:
                saddle_points.append((matrix[i][j], i, j))

    return saddle_points

matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

points = find_saddle_points(matrix)

if points:
    print("Найденные седловые точки:")
    for val, r, c in points:
        print(f"Значение: {val} | Координаты (индексы с 0): строка {r}, столбец {c}")
else:
    print("Седловых точек не найдено")