import re


DELTAS = ((-1, 0), (1, 0), (0, -1), (0, 1), (-1, -1), (-1, 1), (1, -1), (1, 1))

def count_bombs(row: int, col: int, bombs_coords: set[tuple]) -> int:
    return sum((dx + row, dy + col) in bombs_coords for dx, dy in DELTAS)

def format_grid(grid: list) -> str:
    return '\n'.join(' '.join(map( str, row)) for row in grid)

size = int(input())
bombs_count = int(input())
bombs_x_y = set(tuple(map(int, re.findall(r"\d+", input()))) for _ in range(bombs_count))

matrix = []
for r in range(size):
    matrix.append([count_bombs(r, c, bombs_x_y) if (r, c) not in bombs_x_y else "*" for c in range(size)])

print(format_grid(matrix))
