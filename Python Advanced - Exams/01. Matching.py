def leftovers(label: str, container) -> str:
    return f"{label}: {', '.join(str(x) for x in container) or 'none'}"


males = list(map(int, input().split()))
females = list(map(int, input().split()))

matches = 0

while females and males:
    female = females[0]
    male = males[-1]

    if male <= 0:
        males.pop()
    elif male % 25 == 0:
        males.pop()
        if males:
            males.pop()
    elif female <= 0:
        females.pop(0)
    elif female % 25 == 0:
        females.pop(0)
        if females:
            females.pop(0)
    elif female == male:
        matches += 1
        males.pop()
        females.pop(0)
    else:
        females.pop(0)
        males[-1] -= 2
        if males[-1] <= 0:
            males.pop()

header = f"Matches: {matches}"
res = [header, leftovers("Males left", reversed(males)), leftovers("Females left", females)]
print('\n'.join(res))
