from collections.abc import Callable


Kid = tuple[int, str]

def move(remaining: list, target: list, matches: Callable[[Kid], bool]) -> None:   # kid - (num, name)
    found = [kid for kid in remaining if matches(kid)]
    if len(found) == 1:
        target.append(found[0])
        remaining.remove(found[0])


def naughty_or_nice_list(santa_list: list, *args, **kwargs) -> str:
    kids_lists = {"Nice": [], "Naughty": [], "Not found": [*santa_list]}
    remaining = kids_lists["Not found"]
    for comm in args:
        num, status = comm.split("-")
        num: int = int(num)
        move(remaining, kids_lists[status], lambda kid: kid[0] == num)

    for name, status in kwargs.items():
        move(remaining, kids_lists[status], lambda kid: kid[1] == name)

    return '\n'.join(f"{status}: {', '.join(name for _, name in kids_lists[status])}"
                     for status, name in kids_lists.items() if kids_lists[status]
    )