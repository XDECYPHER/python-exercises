def find_saddle_points(matrix):
    """Возвращает список (значение, строка, столбец) для всех седловых точек:
    элемент - минимум в своей строке и одновременно максимум в своём столбце."""
    n = len(matrix)
    row_mins = [min(row) for row in matrix]
    col_maxs = [max(matrix[i][j] for i in range(n)) for j in range(n)]

    result = []
    for i in range(n):
        for j in range(n):
            value = matrix[i][j]
            if value == row_mins[i] and value == col_maxs[j]:
                result.append((value, i, j))
    return result


def main():
    matrix = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9],
    ]

    print("Матрица:")
    for row in matrix:
        print(row)

    points = find_saddle_points(matrix)
    if points:
        print("\nСедловые точки:")
        for value, i, j in points:
            print(f"значение {value}, строка {i}, столбец {j}")
    else:
        print("\nСедловых точек нет")


if __name__ == "__main__":
    main()
