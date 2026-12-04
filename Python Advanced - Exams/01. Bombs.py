from collections import deque


BOMBS = {40: "Datura Bombs", 60: "Cherry Bombs", 120: "Smoke Decoy Bombs"}
REQUIRED = 3


def describe(label: str, items: list[int] | deque[int]) -> str:
    return f"{label}: {', '.join(str(x) for x in items)}" or 'empty'


effects = deque(map(int, input().split(", ")))
casings = list(map(int, input().split(", ")))
pouch = {name: 0 for name in sorted(BOMBS.values())}
filled = False

while effects and casings:
    bomb = BOMBS.get(effects[0] + casings[-1])
    if bomb:
        pouch[bomb] += 1
        effects.popleft()
        casings.pop()
        filled = all(count >= REQUIRED for count in pouch.values())
        if filled:
            break
    else:
        casings[-1] -= 5

if filled:
    header = "Bene! You have successfully filled the bomb pouch!"
else:
    header = "You don't have enough materials to fill the bomb pouch."

res = [header, describe("Bomb Effects", effects), describe("Bomb Casings", casings)]
res.extend(f"{b_name}: {count}" for b_name, count in pouch.items())

print('\n'.join(res))