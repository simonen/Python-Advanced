from collections import deque


MIN_ENERGY = 5

elves = deque(map(int, input().split()))
materials = list(map(int, input().split()))

energy_used = 0
turn = 0
total_toys = 0

while elves and materials:
    elf_energy = elves.popleft()
    if elf_energy < MIN_ENERGY:
        continue

    turn += 1
    is_third = (turn % 3 == 0)
    is_fifth = (turn % 5 == 0)

    box = materials.pop()
    needed_energy = box * (2 if is_third else 1)
    if elf_energy < needed_energy:
        elves.append(elf_energy * 2)
        materials.append(box)
        continue

    cookies = 0 if is_fifth else 1
    new_toys = 2 if is_third else 1
    if is_fifth:
        new_toys = 0

    energy_used += needed_energy
    total_toys += new_toys
    elf_energy -= needed_energy
    elf_energy += cookies
    elves.append(elf_energy)


res = [f"Toys: {total_toys}", f"Energy: {energy_used}"]
if elves:
    res.append(f"Elves left: {', '.join(str(x) for x in elves)}")
if materials:
    res.append(f"Boxes left: {', '.join(str(x) for x in materials)}")

print('\n'.join(res))
