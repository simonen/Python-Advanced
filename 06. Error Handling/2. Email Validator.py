class NameTooShortError(Exception):
    ...


class MustContainAtSymbolError(Exception):
    ...


class InvalidDomainError(Exception):
    ...


while True:
    line = input()
    if line == "End":
        break

    if not "@" in line:
        raise MustContainAtSymbolError("Email must contain @")

    name, domain = line.split("@")
    if len(name) <= 4:
        raise NameTooShortError("Name must be more than 4 characters")

    tld = domain.split(".")[-1]
    if tld not in ["com", "bg", "org", "net"]:
        raise InvalidDomainError("Domain must be one of the following: .com, .bg, .org, .net")

    print("Email is valid")