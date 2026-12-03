from decimal import Decimal


def plant_garden(garden_space: float, *allowed: tuple[str, float], **requested: int) -> str:
    available_space = Decimal(str(garden_space))
    # intersect requested and allowed
    plant_sizes = {plant: Decimal(str(size)) for plant, size in allowed if plant in requested}
    wanted = {plant: requested[plant] for plant in sorted(plant_sizes)}

    planted = {}
    for plant, requested_qty in wanted.items():
        plant_size = plant_sizes[plant]
        max_fit = int(available_space / plant_size)
        accepted_qty = min(max_fit, requested_qty)
        if accepted_qty > 0:
            planted[plant] = accepted_qty
            available_space -= accepted_qty * plant_size

    if wanted == planted:
        header = f"All plants were planted! Available garden space: {available_space:.1f} sq meters."
    else:
        header = "Not enough space to plant all requested plants!"

    res = [header, "Planted plants:"]
    res.extend(f"{plant}: {quantity}" for plant, quantity in planted.items())
    return '\n'.join(res)


print(plant_garden(50.0, ("rose", 2.5), ("tulip", 1.2), ("sunflower", 3.0), rose=10, tulip=20))
print(plant_garden(20.0, ("rose", 2.0), ("tulip", 1.2), ("sunflower", 3.0), rose=10, tulip=20, sunflower=5))
print(plant_garden(2.0, ("rose", 2.5), ("tulip", 1.2), ("daisy", 0.2), rose=4, tulip=15, sunflower=3, daisy=4))
print(plant_garden(50.0, ("tulip", 1.2), ("sunflower", 3.0), rose=10, tulip=20, daisy=1))
print(Decimal(str(1.0)) - Decimal(str(0.0001)))