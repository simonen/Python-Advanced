DELTAS = {"up": (-1, 0), "down": (1, 0), "left": (0, -1), "right": (0, 1)}

def step(r: int, c: int, direction: str) -> tuple[int, int]:
    d_x, d_y = DELTAS[direction]
    return r + d_x, c + d_y

def is_valid(r: int, c: int, grid: list):
    return 0 <= r < len(grid) and 0 <= c < len(grid[0])

def format_grid(grid: list):
    res = [f"{''.join(row)}" for row in grid]
    return "\n".join(res)


rows, cols = map(int, input().split(", "))
matrix = [list(input()) for _ in range(rows)]
# print(format_grid(matrix))
c_x, c_y = next((x, y) for x in range(rows) for y in range(cols) if matrix[x][y] == "C")
i_x, i_y = c_x, c_y
bombs = set((x, y) for x in range(rows) for y in range(cols) if matrix[x][y] == "B")
time_left = 16
time_needed = 0
outcome = None # "defused", "exploded" or "killed"

while outcome is None:
    comm = input()
    matrix[c_x][c_y] = "*"
    if comm == "defuse":
        if (c_x, c_y) in bombs:
            time_left -= 4
            if time_left >= 0:
                matrix[c_x][c_y] = "D"
                outcome = "defused"
                break
            if time_left < 0:
                matrix[c_x][c_y] = "X"
                outcome = "exploded"
                time_needed = -time_left
                break
        time_left -= 2
    else:
        time_left -= 1

    if time_left <= 0:
        outcome = "exploded"
        break

    if comm == "defuse":
        continue

    n_x, n_y = step(c_x, c_y, comm)
    if not is_valid(n_x, n_y, matrix):
        matrix[c_x][c_y] = "C"
        continue

    if (c_x, c_y) in bombs:
        matrix[c_x][c_y] = "B"

    if matrix[n_x][n_y] == "T":
        matrix[n_x][n_y] = "*"
        outcome = "killed"
        break

    c_x, c_y = n_x, n_y
    matrix[c_x][c_y] = "C"

    # print(format_grid(matrix))
    # print(time_left)

matrix[i_x][i_y] = "C"

if outcome == "defused":
    print(f"Counter-terrorist wins!\n"
          f"Bomb has been defused: {time_left} second/s remaining.")

if outcome in ["killed", "exploded"]:
    print("Terrorists win!")

if outcome == "exploded":
    print("Bomb was not defused successfully!")
    print(f"Time needed: {time_needed} second/s.")

print(format_grid(matrix))