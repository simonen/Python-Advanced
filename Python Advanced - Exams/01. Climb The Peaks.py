from collections import deque


DAYS = 7
PEAKS = {"Vihren": 80, "Kutelo": 90, "Banski Suhodol": 100, "Polezhan": 60, "Kamenitza": 70}

food = list(map(int, input().split(", ")))
stamina = deque(map(int, input().split(", ")))

peaks_to_conquer = deque(PEAKS.items())
days_left = DAYS
conquered = []

while days_left and peaks_to_conquer:
    name, difficulty = peaks_to_conquer[0]
    if food.pop() + stamina.popleft() >= difficulty:
        peaks_to_conquer.popleft()
        conquered.append(name)
    days_left -= 1

if not peaks_to_conquer:
    header = "Alex did it! He climbed all top five Pirin peaks in one week -> @FIVEinAWEEK"
else:
    header = "Alex failed! He has to organize his journey better next time -> @PIRINWINS"

res = [header]
if conquered:
    res.append("Conquered peaks:")
    res.extend(conquered)

print("\n".join(res))
