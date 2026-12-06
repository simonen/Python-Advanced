def list_manipulator(nums: list[int], *args) -> list:
    action, position, *rest = args
    count = rest[0] if rest else 1
    if action == "add":
        if position == "beginning":
            return [*rest, *nums]
        return [*nums, *rest]
    elif action == "remove":
        if position == "beginning":
            return nums[count:]
        return nums[:max(0, len(nums) - count)]
    return [*nums]


print(list_manipulator([1, 2, 3], "remove", "end"))
print('---------')
print(list_manipulator([1, 2, 3], "remove", "beginning"))
print('---------')
print(list_manipulator([1, 2, 3], "add", "beginning", 20))
print('---------')
print(list_manipulator([1, 2, 3], "add", "end", 30))
print('---------')
print(list_manipulator([1, 2, 3], "remove", "end", 2))
print('---------')
print(list_manipulator([1, 2, 3], "remove", "beginning", 2))
print('---------')
print(list_manipulator([1, 2, 3], "add", "beginning", 20, 30, 40))
print('---------')
print(list_manipulator([1, 2, 3], "add", "end", 30, 40, 50))
