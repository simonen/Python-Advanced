DELTAS = {"up": (-1, 0), "down": (1, 0), "left": (0, -1), "right": (0, 1)}

def step(r: int, c: int, direction: str) -> tuple[int, int]:
    d_x, d_y = DELTAS[direction]
    return r + d_x, c + d_y

def format_grid(grid: list) -> str:
    res = [f"{''.join(row)}" for row in grid]
    return "\n".join(res)


rows, cols = map(int, input().split(", "))
matrix = [list(input()) for _ in range(rows)]
c_x, c_y = next((x, y) for x in range(rows) for y in range(cols) if matrix[x][y] == "C")
i_x, i_y = c_x, c_y
bombs = set((x, y) for x in range(rows) for y in range(cols) if matrix[x][y] == "B")
time_left = 16
time_needed = 0
outcome = None # "defused", "exploded" or "killed"

while outcome is None:
    comm = input()
    if comm == "defuse":
        if (c_x, c_y) in bombs:
            time_left -= 4
            if time_left >= 0:
                matrix[c_x][c_y] = "D"
                outcome = "defused"
                break
            else:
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
    if not 0 <= n_x < rows and 0 <= n_y < cols:
        continue

    c_x, c_y = n_x, n_y
    if matrix[c_x][c_y] == "T":
        matrix[c_x][c_y] = "*"
        outcome = "killed"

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