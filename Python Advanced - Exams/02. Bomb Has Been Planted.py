DELTAS = {"up": (-1, 0), "down": (1, 0), "left": (0, -1), "right": (0, 1), "defuse": (0, 0)}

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
# print(matrix)
# print(format_grid(matrix))
c_x, c_y = next((x, y) for x in range(rows) for y in range(cols) if matrix[x][y] == "C")
i_x, i_y = c_x, c_y
bombs = set((x, y) for x in range(rows) for y in range(cols) if matrix[x][y] == "B")
timer = 16
is_win = False
is_lose = False
is_bombed = False

while True:
    matrix[c_x][c_y] = "*"
    comm = input()
    timer -= 1
    if comm == "defuse":
        timer -= 1
        if (c_x, c_y) in bombs:
            timer -= 2
            if timer >= 0:
                matrix[c_x][c_y] = "D"
                is_win = True
                break

            matrix[c_x][c_y] = "X"

    if timer <= 0:
        is_bombed = True
        is_lose = True
        break

    n_x, n_y = step(c_x, c_y, comm)
    if not is_valid(n_x, n_y, matrix):
        matrix[c_x][c_y] = "C"
        continue

    if (c_x, c_y) in bombs:
        matrix[c_x][c_y] = "B"

    if matrix[n_x][n_y] == "T":
        matrix[n_x][n_y] = "*"
        is_lose = True
        break

    c_x, c_y = n_x, n_y
    matrix[c_x][c_y] = "C"

    # print(format_grid(matrix))
    # print(timer)

matrix[i_x][i_y] = "C"

if is_win:
    print(f"Counter-terrorist wins!\n"
          f"Bomb has been defused: {timer} second/s remaining.")

if is_lose:
    print("Terrorists win!")

if is_bombed:
    print("Bomb was not defused successfully!")
    print(f"Time needed: {-timer} second/s.")

print(format_grid(matrix))