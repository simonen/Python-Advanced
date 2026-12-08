SIZE = 6
DELTAS = {"up": (-1, 0), "down": (1, 0), "left": (0, -1), "right": (0, 1)}
DEPOSITS = {"W": "Water", "M": "Metal", "C": "Concrete"}

def step(row: int, col: int, direction: str):
    dx, dy = DELTAS[direction]
    return (row + dx) % SIZE, (col + dy) % SIZE


matrix = [list(input().split()) for _ in range(SIZE)]
commands = input().split(", ")

rover_x, rover_y = next((i, j) for i in range(SIZE) for j in range(SIZE) if matrix[i][j] == "E")
broken_at = None
deposits_found_count = {"W": 0, "M": 0, "C": 0}
deposits_log = []

for command in commands:
    next_x, next_y = step(rover_x, rover_y, command)
    cell = matrix[next_x][next_y]
    if cell == "R":
        broken_at = (next_x, next_y)
        break

    if cell in DEPOSITS:
        deposits_log.append((DEPOSITS[cell], (next_x, next_y)))
        deposits_found_count[cell] += 1

    rover_x, rover_y = next_x, next_y

output = [f"{depo} deposit found at {coords}" for depo, coords in deposits_log]

if broken_at is not None:
    output.append(f"Rover got broken at {broken_at}")

if all(deposits_found_count.values()): # 0 -> False
    output.append("Area suitable to start the colony.")
else:
    output.append("Area not suitable to start the colony.")

print("\n".join(output))