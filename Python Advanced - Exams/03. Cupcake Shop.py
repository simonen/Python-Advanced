def stock_availability(inventory: list, purpose: str, *args) -> list:
    if purpose == "delivery":
        return [*inventory, *args]

    if not args:
        return inventory[1:]

    if isinstance(args[0], int):
        return inventory[args[0]:]

    return [i for i in inventory if i not in args]

print(stock_availability(["choco", "vanilla", "banana"], "delivery", "caramel", "berry"))
print(stock_availability(["chocolate", "vanilla", "banana"], "delivery", "cookie","banana"))
print(stock_availability(["chocolate", "vanilla", "banana"], "sell"))
print(stock_availability(["chocolate", "vanilla", "banana"], "sell", 3))
print(stock_availability(["chocolate", "chocolate", "banana"], "sell", "chocolate"))
print(stock_availability(["cookie", "chocolate", "banana"], "sell", "chocolate"))
print(stock_availability(["chocolate", "vanilla", "banana"], "sell", "cookie"))
