from collections import deque


def best_list_pureness(numbers: list, k: int) -> str:
    new_nums = deque(numbers)
    total = sum(numbers)
    n = len(numbers)
    curr_sum = sum(i * n for i, n in enumerate(new_nums))
    purest, rotations = curr_sum, 0
    for i in range(k + 1):
        if curr_sum > purest:
            purest, rotations = curr_sum, i
        curr_sum += total - n * new_nums[-1]
        new_nums.rotate(1)

    return f"Best pureness {purest} after {rotations} rotations"

test = ([4, 3, 2, 6], 4)
result = best_list_pureness(*test)
print(result)

test = ([7, 9, 2, 5, 3, 4], 3)
result = best_list_pureness(*test)
print(result)

test = ([1, 2, 3, 4, 5], 10)
result = best_list_pureness(*test)
print(result)
# a = [4, 3, 2, 6], sum(a) = 15
# [(0, 4), (1, 3), (2, 2), (3, 6)] - P0 = 0 + 3 + 4 + 18 = 25 >> P1 = (1, 4), (2, 3), (3, 2), (4, 6) = 40
# => P1 = P0 + S(a) before rotation. => [P1 = P0 + sum(a) - len(a) * a[-1] = 25 + 15 - 4 * 6 = 16]
# [(0, 6), (1, 4), (2, 3), (3, 2)] - 16
