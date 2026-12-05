def flights(*args: str | int) -> dict[str, int]:
    data = args[:args.index("Finish")]
    res = {}
    for dest, people in zip(data[::2], data[1::2]):
        res[dest] = res.get(dest, 0) + people
    return res


print(flights('Vienna', 256, 'Vienna', 26, 'Morocco', 98, 'Paris', 115, 'Finish', 'Paris', 15))
print(flights('London', 0, 'New York', 9, 'Aberdeen', 215, 'Sydney', 2, 'New York', 300, 'Nice', 0, 'Finish'))
print(flights('Finish', 'New York', 90, 'Aberdeen', 300, 'Sydney', 0))
