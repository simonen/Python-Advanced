DELTAS = {"up": (-1, 0), "down": (1, 0), "left": (0, -1), "right": (0, 1)}

def step(x: int, y: int, direction: str, grid_size: int) -> tuple[int, int]:
    d_x, d_y = DELTAS[direction]
    return (x + d_x) % grid_size, (y + d_y) % grid_size

size = int(input())
matrix = [input().split() for _ in range(size)]

p_x, p_y = next((i, j) for i in range(size) for j in range(size) if matrix[i][j] == "P")
coins = set((int(i), int(j)) for i in range(size) for j in range(size) if matrix[i][j].isdigit())
collected_coins = 0
walked_path = [[p_x, p_y]]

while True:
    command = input()
    n_x, n_y = step(p_x, p_y, command, size)
    walked_path.append([n_x, n_y])
    if matrix[n_x][n_y] == 'X':
        collected_coins //= 2
        break

    if (n_x, n_y) in coins:
        collected_coins += int(matrix[n_x][n_y])
        coins.discard((n_x, n_y))
        if collected_coins >= 100:
            break

    p_x, p_y = n_x, n_y

if collected_coins >= 100:
    header = f"You won! You've collected {collected_coins} coins."
else:
    header = f"Game over! You've collected {collected_coins} coins."

res = [header, "Your path:"]
res.extend(str(p) for p in walked_path)
print('\n'.join(res))