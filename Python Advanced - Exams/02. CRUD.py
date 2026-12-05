import re

SIZE = 6
DELTAS = {"up": (-1, 0), "down": (1, 0), "left": (0, -1), "right": (0, 1)}

def step(x: int, y: int, direct: str) -> tuple[int, int]:
    dx, dy = DELTAS[direct]
    return x + dx, y + dy


matrix = [input().split() for _ in range(SIZE)]
s_x, s_y = map(int, re.findall(r"\d+", input()))

while True:
    command = input().split(", ")
    if command[0] == "Stop":
        break

    action, direction, *value = command
    n_x, n_y = step(s_x, s_y, direction)
    empty = matrix[n_x][n_y] == "."
    if action == "Create" and empty:
        matrix[n_x][n_y] = value[0]
    elif not empty:
        if action == "Update":
            matrix[n_x][n_y] = value[0]
        elif action == "Delete":
            matrix[n_x][n_y] = "."
        elif action == "Read":
            print(matrix[n_x][n_y])

    s_x, s_y = (n_x, n_y)

for row in matrix:
    print(*row)