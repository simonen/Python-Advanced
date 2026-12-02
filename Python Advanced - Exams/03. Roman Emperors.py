def list_roman_emperors(*args: tuple[str, bool], **kwargs: int) -> str:
    successful = [(name, kwargs[name]) for name, good in args if good]
    unsuccessful = [(name, kwargs[name]) for name, good in args if not good]
    successful.sort(key=lambda x: (-x[1], x[0]))
    unsuccessful.sort(key=lambda x: (x[1], x[0]))
    res = [f"Total number of emperors: {len(args)}"]
    if successful:
        res.append("Successful emperors:")
        res.extend(f"****{name}: {rule}" for name, rule in successful)
    if unsuccessful:
        res.append("Unsuccessful emperors:")
        res.extend(f"****{name}: {rule}" for name, rule in unsuccessful)
    return '\n'.join(res)


print(list_roman_emperors(("Augustus", True), ("Nero", False), Augustus=40, Nero=14,))
print(list_roman_emperors(("Augustus", True), ("Trajan", True), ("Nero", False), ("Caligula", False), ("Pertinax", False), ("Vespasian", True), Augustus=40, Trajan=19, Nero=14, Caligula=4, Pertinax=4, Vespasian=19,))
print(list_roman_emperors(("Augustus", True), ("Trajan", True), ("Claudius", True), Augustus=40, Trajan=19, Claudius=13,))
