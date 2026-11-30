def math_operations(*args: tuple[float|int], a: float, s: float, d: float, m: float) -> str:
    args = list(args)
    dic = {"a": a, "s": s, "d": d, "m": m}
    funcs = {"a": lambda x, y: x + y,
             "s": lambda x, y: x - y,
             "d": lambda x, y: x / y if y != 0 else x,
             "m": lambda x, y: x * y}
    while args:
        for op in dic:
            arg = args.pop(0)
            dic[op] = funcs[op](dic[op], arg)
            if not args:
                break
    sorted_values_keys = sorted(dic.items(), key=lambda x: (-x[1], x[0]))
    res = [f"{key}: {value:.1f}" for key, value in sorted_values_keys]
    return "\n".join(res)