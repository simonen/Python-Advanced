from collections import Counter


def numbers_searching(*args):
    missing = set([x for x in range(min(args), max(args))]) - set(args)
    duplicates = {k for k, v in Counter(args).items() if v > 1}
    # sum(range(lo, hi + 1)) - sum(set(args)) # if only 1 missing
    return [max(missing), sorted(duplicates)]


print(numbers_searching(1, 2, 4, 2, 5, 4))
print(numbers_searching(5, 5, 9, 10, 7, 8, 7, 9))
print(numbers_searching(50, 50, 47, 47, 48, 45, 49, 44, 47, 45, 44, 44, 48, 44, 48))
