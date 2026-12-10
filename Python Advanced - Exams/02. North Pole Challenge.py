DELTAS = {"up": (-1, 0), "down": (1, 0), "left": (0, -1), "right": (0, 1)}


def step(row: int, col: int, direction: str, size_x:int, size_y: int) -> tuple[int, int]:
    dx, dy = DELTAS[direction]
    return (row + dx) % size_x, (col + dy) % size_y


def format_grid_rows(grid: list[list[str]]) -> list:
    res = [f"{' '.join(row)}" for row in grid]
    return res


rows, cols = map(int, input().split(", "))
matrix = [list(input().split()) for _ in range(rows)]

player_x, player_y = next((i, j) for i in range(rows) for j in range(cols) if matrix[i][j] == "Y")
collected = {"D": 0, "G": 0, "C": 0}
symbol_mapping = {"D": "Christmas decorations", "G": "Gifts", "C": "Cookies"}
remaining_items = sum(cell in collected for row in matrix for cell in row)
is_christmas = False

while not is_christmas:
    command = input()
    if command == "End":
        break

    move, steps = command.split("-")
    steps = int(steps)
    for i in range(steps):
        next_x, next_y = step(player_x, player_y, move, rows, cols)
        next_cell = matrix[next_x][next_y]
        if next_cell in collected:
            collected[next_cell] += 1
            remaining_items -= 1

        matrix[player_x][player_y] = "x"
        player_x, player_y = next_x, next_y
        if remaining_items == 0:
            is_christmas = True
            break

    matrix[player_x][player_y] = "Y"
    print('\n'.join(format_grid_rows(matrix)))


output = ["You've collected:"]
if is_christmas:
    output = ["Merry Christmas!"] + output

output.extend([f"- {quantity} {symbol_mapping[item]}" for item, quantity in collected.items()])
output.extend(format_grid_rows(matrix))

print("\n".join(output))
