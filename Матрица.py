def find_saddle_points(matrix):
    n = len(matrix)
    if n == 0:
        return []

    row_mins = [min(row) for row in matrix]

    col_maxs = [max(matrix[i][j] for i in range(n)) for j in range(n)]

    saddle_points = []
    for i in range(n):
        for j in range(n):
            val = matrix[i][j]
            if val == row_mins[i] and val == col_maxs[j]:
                saddle_points.append((val, i, j))

    return saddle_points

matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

points = find_saddle_points(matrix)

if points:
    print("Найденные седловые точки:")
    for value, row, col in points:
        print(f"Значение: {value} | Координаты (индексы с 0): [{row}][{col}] | Строка {row + 1}, столбец {col + 1}")
else:
    print("Седловые точки в матрице не найдены")
