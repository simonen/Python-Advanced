DELTAS = {"up": (-1, 0), "down": (1, 0), "left": (0, -1), "right": (0, 1)}


def step(x: int, y: int, direction: str) -> tuple[int, int]:
    d_x, d_y = DELTAS[direction]
    return x + d_x, y + d_y


def format_grid(grid: list) -> str:
    res = [f"{' '.join(row)}" for row in grid]
    return '\n'.join(res)


size = int(input())
matrix = [list(input().split()) for _ in range(size)]
s_x, s_y = next((r, c) for r in range(size) for c in range(size) if matrix[r][c] == "S")
RESOURCES = 100
RES_CONSUMPTION = 5
REFUEL = 10
# print(format_grid(matrix))
outcome = None  # "lost", "stranded", "planet"
matrix[s_x][s_y] = "."

while True:
    if RESOURCES < 5:
        outcome = "stranded"
        break

    command = input()
    RESOURCES -= RES_CONSUMPTION
    n_x, n_y = step(s_x, s_y, command)
    if not 0 <= n_x < len(matrix) or not 0 <= n_y < len(matrix[0]):
        outcome = "lost"
        break

    if matrix[n_x][n_y] == "P":
        outcome = "planet"
        break
    if matrix[n_x][n_y] == "M":
        RESOURCES -= RES_CONSUMPTION
        matrix[n_x][n_y] = '.'
    if matrix[n_x][n_y] == "R":
        RESOURCES = min(RESOURCES + REFUEL, 100)

    s_x, s_y = n_x, n_y
    # matrix[s_x][s_y] = "S"
    # print(format_grid(matrix))
    # print(RESOURCES)

if outcome == "planet":
    print(f"Mission accomplished! The spaceship reached Planet B with {RESOURCES} resources left.")
else:
    matrix[s_x][s_y] = "S"

if outcome == "lost":
    print("Mission failed! The spaceship was lost in space.")

if outcome == "stranded":
    print("Mission failed! The spaceship was stranded in space.")

print(format_grid(matrix))