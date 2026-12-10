tasks = list(map(int, input().split(", ")))
target = tasks[int(input())]
cycles = 0

for index, job in sorted(enumerate(tasks), key=lambda x: x[1]):
    cycles += job
    if index == target_index:
        break

print(cycles)

# If order of execution not important
# cycles = [job for index, job in enumerate(tasks)
#     if job < target or (job == target and index <= target_index)]

# The cycles until the target finishes are the total of every job that goes before it,
# plus the target itself. A job goes first if it is shorter, or if it is equal and
# was queued earlier (or is the target itself)