DELTAS = {"up": (-1, 0), "down": (1, 0), "left": (0, -1), "right": (0, 1)}


def step(row: int, col: int, direction: str) -> tuple[int, int]:
    dx, dy = DELTAS[direction]
    return row + dx, col + dy


size = int(input())
matrix = [list(input()) for _ in range(size)]

sub_x, sub_y = next((i, j) for i in range(size) for j in range(size) if matrix[i][j] == "S")
mine_hits: int = 0
cruisers_destroyed: int = 0

while mine_hits < 3 and cruisers_destroyed < 3:
    command: str = input()
    next_x, next_y = step(sub_x, sub_y, command)
    cell: str = matrix[next_x][next_y]
    if cell == "*":
        mine_hits += 1
    elif cell == "C":
        cruisers_destroyed += 1

    matrix[sub_x][sub_y] = "-"
    sub_x, sub_y = next_x, next_y
    matrix[sub_x][sub_y] = "S"

output = []
if cruisers_destroyed == 3:
    output = ["Mission accomplished, U-9 has destroyed all battle cruisers of the enemy!"]
elif mine_hits == 3:
    output = [f"Mission failed, U-9 disappeared! Last known coordinates [{sub_x}, {sub_y}]!"]

output.extend([f"{''.join(row)}" for row in matrix])
print('\n'.join(output))
