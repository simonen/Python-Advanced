from collections import deque


GIFTS = (
    ("Gemstone", 100, 199),
    ("Porcelain Sculpture", 200, 299),
    ("Gold", 300, 399),
    ("Diamond Jewellery", 400, 499)
)

SUCCESS_PAIRS = (("Gemstone", "Porcelain Sculpture"), ("Gold", "Diamond Jewellery"))


def find_gift(resources) -> str | None:
    for name, low, high in GIFTS:
        if low <= resources <= high:
            return name
    return None


materials = list(map(int, input().split()))
magic_levels = deque(map(int, input().split()))
crafted = {}

while materials and magic_levels:
    material = materials.pop()
    magic = magic_levels.popleft()
    total = material + magic
    if total < 100:
        if total % 2 == 0:
            total = material * 2 + magic * 3
        else:
            total *= 2
    if total > 499:
        total /= 2

    gift = find_gift(total)
    crafted[gift] = crafted.get(gift, 0) + 1

pair = any(first in crafted and second in crafted for first, second in SUCCESS_PAIRS)
res = ["The wedding presents are made!" if pair else "Aladdin does not have enough wedding presents."]

if materials:
    res.append(f"Materials left: {', '.join(str(x) for x in materials)}")
if magic_levels:
    res.append(f"Magic left: {', '.join(str(x) for x in magic_levels)}")

res.extend(f"{present}: {count}" for present, count in sorted(crafted.items()))
print('\n'.join(res))