import re


SIZE = 7
START_SCORE = 501
DT_MULTIPLIERS = {"D": 2, "T": 3}

def calculate_score(grid: list, x: int, y: int):
    boundary_positions = ((0, y), (SIZE - 1, y), (x, 0), (x, SIZE - 1))
    cell = grid[x][y]
    if cell not in ["D", "T"]:
        return int(cell)
    boundary_sum = sum(int(grid[r][c]) for r, c in boundary_positions)
    return boundary_sum * DT_MULTIPLIERS[cell]


players = [input(), input()]
matrix = [input().split() for _ in range(SIZE)]

turn = 0
throws = [0, 0]
players_score = [START_SCORE, START_SCORE]

while True:
    p_x, p_y = map(int, re.findall(r"\d+", input()))
    who = turn % 2
    turn += 1
    throws[who] += 1
    if not (0 <= p_x < SIZE and 0 <= p_y < SIZE):
        continue

    if matrix[p_x][p_y] == "B":
        break

    points = calculate_score(matrix, p_x, p_y)
    players_score[who] -= points
    if players_score[who] <= 0:
        break

res = f"{players[who]} won the game with {throws[who]} throws!"
print(res)