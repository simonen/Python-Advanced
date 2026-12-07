from collections import deque


DIV_CHECK: tuple = (
    ("Palm Fireworks", lambda x: x % 3 == 0 and x % 5 != 0),
    ("Willow Fireworks", lambda x: x % 5 == 0 and x % 3 != 0),
    ("Crossette Fireworks", lambda x: x % 15 == 0)
)

effects: deque[int] = deque(x for x in map(int, input().split(", ")) if x > 0)
powers: list[int] = [x for x in map(int, input().split(", ")) if x > 0]

crafted_fireworks: dict[str, int] = {"Palm Fireworks": 0, "Willow Fireworks": 0, "Crossette Fireworks": 0}
success: bool = False

while effects and powers and not success:
    effect: int = effects.popleft()
    explosive_power: int = powers.pop()
    for name, condition in DIV_CHECK:
        if condition(effect + explosive_power):
            crafted_fireworks[name] += 1
            success = all(count >= 3 for count in crafted_fireworks.values())
            break
    else:
        if effect > 1:
            effects.append(effect - 1)
        powers.append(explosive_power)


header: str = "Congrats! You made the perfect firework show!" \
    if success else "Sorry. You can't make the perfect firework show."

res: list[str] = [header]
if effects:
    res.append(f"Firework Effects left: {', '.join(str(x) for x in effects)}")

if powers:
    res.append(f"Explosive Power left: {', '.join(str(x) for x in powers)}")

res.extend(f"{name}: {count}" for name, count in crafted_fireworks.items())
print('\n'.join(res))