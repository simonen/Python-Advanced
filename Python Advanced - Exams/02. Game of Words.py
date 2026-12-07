DELTAS = {"up": (-1, 0), "down": (1, 0), "left": (0, -1), "right": (0, 1)}

def step(x: int, y: int, direction: str) -> tuple[int, int]:
    dx, dy = DELTAS[direction]
    return x + dx, y + dy


def format_grid(grid: list) -> str:
    return '\n'.join(f"{''.join(row)}" for row in grid)


string = list(input())
size = int(input())
matrix = [list(input()) for _ in range(size)]
p_x, p_y = next((i, j) for i in range(size) for j in range(size) if matrix[i][j] == "P")

for _ in range(int(input())):
    comm = input()
    next_x, next_y = step(p_x, p_y, comm)
    if 0 <= next_x < size and 0 <= next_y < size:
        char = matrix[next_x][next_y]
        if char != '-':
            string.append(char)
            matrix[next_x][next_y] = "-"

        matrix[p_x][p_y] = "-"
        matrix[next_x][next_y] = "P"
        p_x, p_y = next_x, next_y
    elif string:
        string.pop()

res = [''.join(string), format_grid(matrix)]
print('\n'.join(res))
