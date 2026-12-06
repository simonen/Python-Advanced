from collections import deque


MAX_INTAKE = 300 # mg/night
CAFF_REDUCE = 30

caffeine_mg = list(map(int, input().split(", ")))
drinks = deque(map(int, input().split(", ")))

total_caff_intake = 0

while caffeine_mg and drinks:
    caffeine = caffeine_mg.pop()
    drink = drinks.popleft()
    intake = caffeine * drink 
    if intake + total_caff_intake > MAX_INTAKE:
        drinks.append(drink)
        total_caff_intake -= CAFF_REDUCE
        total_caffeine_taken = max(0, total_caff_intake)
    else:
        total_caff_intake += intake


res = []
if drinks:
    res.append(f"Drinks left: {', '.join(str(x) for x in drinks)}")
else:
    res.append("At least Stamat wasn't exceeding the maximum caffeine.")

res.append(f"Stamat is going to sleep with {total_caff_intake} mg caffeine.")

print('\n'.join(res))