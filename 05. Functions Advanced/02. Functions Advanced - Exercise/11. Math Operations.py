def math_operations(*args: float | int, **kwargs) -> str:
    keys = list(kwargs.keys())
    funcs = {"a": lambda x, y: x + y,
             "s": lambda x, y: x - y,
             "d": lambda x, y: x / y if y != 0 else x,
             "m": lambda x, y: x * y}

    for index, number in enumerate(args):
        key = keys[index % 4]
        kwargs[key] = funcs[key](kwargs[key], number)

    sorted_values_keys = sorted(kwargs.items(), key=lambda x: (-x[1], x[0]))
    res = [f"{key}: {value:.1f}" for key, value in sorted_values_keys]
    return "\n".join(res)


print(math_operations(2.1, 12.56, 0.0, -3.899, 6.0, -20.65, a=1, s=7,
                      d=33, m=15))
print(math_operations(-1.0, 0.5, 1.6, 0.5, 6.1, -2.8, 80.0, a=0, s=(-2.3), d=0, m=0))
print(math_operations(6.0, a=0, s=0, d=5, m=0))