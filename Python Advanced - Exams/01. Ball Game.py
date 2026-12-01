strength = list(map(int, input().split()))
accuracy = list(map(int, input().split()))
goals = 0

while strength and accuracy:
    curr_str = strength.pop()
    curr_acc = accuracy.pop(0)
    res = curr_str + curr_acc
    if res == 100:
        goals += 1
        continue
    elif res > 100:
        curr_str -= 10
        strength.append(curr_str)
        accuracy.append(curr_acc)
        continue

    if curr_str < curr_acc:
        accuracy.insert(0, curr_acc)
    elif curr_str > curr_acc:
        strength.append(curr_str)
    elif curr_str == curr_acc:
        strength.append(curr_str + curr_acc)


if goals == 3:
    print("Paul scored a hat-trick!")
elif goals == 0:
    print("Paul failed to score a single goal.")
elif goals > 3:
    print("Paul performed remarkably well!")
elif 0 < goals < 3:
    print("Paul failed to make a hat-trick.")

if goals > 0:
    print(f"Goals scored: {goals}")

if strength:
    print(f"Strength values left: {', '.join(str(x) for x in strength)}")

if accuracy:
    print(f"Accuracy values left: {', '.join(str(x) for x in accuracy)}")