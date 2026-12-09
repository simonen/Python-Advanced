def get_magic_triangle(n: int) -> list:
    triangle = [[1], [1, 1]]
    for _ in range(n - 2):
        prev = triangle[-1]
        triangle.append([1, *(a + b for a, b in zip(prev, prev[1:])), 1])

    return triangle