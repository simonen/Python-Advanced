import re

SIZE = 6
MAX_CELL_SIZE = 30
MAX_THROWS = 3
PRIZES = (
    ("Football", 100, 199),
    ("Teddy Bear", 200, 299),
    ("Lego Construction Set", 300, MAX_CELL_SIZE * MAX_THROWS * (SIZE - 1))
)

def column_sum(grid: list, x: int, y: int) -> int:
    rows = len(grid)
    return sum(int(grid[row][y]) for row in range(rows) if row != x)

def collect_prize(points: int) -> str | None:
    for name, low, high in PRIZES:
        if low <= points <= high:
            return name
    return None


matrix = [input().split() for _ in range(SIZE)]
buckets = {(i, j) for i in range(SIZE) for j in range(SIZE) if matrix[i][j] == "B"}
lowest_score = PRIZES[0][1]
score = 0

for _ in range(MAX_THROWS):
    coord_x, coord_y = map(int, re.findall(r"\d+", input()))
    if (coord_x, coord_y) in buckets:
        buckets.discard((coord_x, coord_y))
        score += column_sum(matrix, coord_x, coord_y)


prize = collect_prize(score)
if prize:
    res = f"Good job! You scored {score} points, and you've won {prize}."
else:
    res = f"Sorry! You need {lowest_score - score} points more to win a prize."

print(res)