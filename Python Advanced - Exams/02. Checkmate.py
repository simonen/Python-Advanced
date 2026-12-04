SIZE = 8
DELTAS = {"up": (-1, 0), "down": (1, 0), "left": (0, -1), "right": (0, 1), "top_left": (-1, -1),
          "top_right": (-1, 1), "bottom_left": (1, -1), "bottom_right": (1, 1)}


def step(x: int, y: int, direction: str) -> tuple[int, int]:
    d_x, d_y = DELTAS[direction]
    return x + d_x, y + d_y


def in_bounds(x:int , y: int) -> bool:
    return 0 <= x < SIZE and 0 <= y < SIZE


matrix = [input().split() for _ in range(SIZE)]
killer_queens = []
king = next((i, j) for i in range(SIZE) for j in range(SIZE) if matrix[i][j] == "K")

for move in DELTAS:
    k_x, k_y = king
    for _ in range(SIZE):
        n_x, n_y = step(k_x, k_y, move)
        if not in_bounds(n_x, n_y):
            break
        if matrix[n_x][n_y] == "Q":
            killer_queens.append([n_x, n_y])
            break

        k_x, k_y = n_x, n_y

res = '\n'.join(str(q) for q in killer_queens) or 'The king is safe!'
print(res)