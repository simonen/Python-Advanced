def age_assignment(*args, **kwargs) -> str:
    names, keys = args, kwargs
    dic = {name: keys[name[0]] for name in names}
    names_asc = sorted(dic.items())
    res = [f"{name} is {age} years old." for name, age in names_asc]
    return "\n".join(res)


print(age_assignment("Peter", "George", G=26, P=19))
print(age_assignment("Amy", "Bill", "Willy", W=36,
                     A=22, B=61))
