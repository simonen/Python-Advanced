def plant_garden(garden_space: float, *allowed: tuple[str, float|int], **requested: int):
    planted = []
    success = True
    for plant, required_space in sorted(allowed, key=lambda x: x[0]):
        if plant in requested:
            requested_qty = requested[plant]
            accepted_qty = min(garden_space // required_space, requested_qty)
            if accepted_qty > 0:
                planted.append((plant, accepted_qty))
            if accepted_qty < requested_qty :
                success = False

            garden_space -= int(accepted_qty) * required_space

    if success:
        res = [f"All plants were planted! Available garden space: {garden_space:.1f} sq meters."]
    else:
        res = ["Not enough space to plant all requested plants!"]

    res.append("Planted plants:")
    res.extend(f"{plant}: {int(quantity)}" for plant, quantity in planted)
    return '\n'.join(res)


print(plant_garden(50.0, ("rose", 2.5), ("tulip", 1.2), ("sunflower", 3.0), rose=10, tulip=20))
print(plant_garden(20.0, ("rose", 2.0), ("tulip", 1.2), ("sunflower", 3.0), rose=10, tulip=20, sunflower=5))
print(plant_garden(2.0, ("rose", 2.5), ("tulip", 1.2), ("daisy", 0.2), rose=4, tulip=15, sunflower=3, daisy=4))
print(plant_garden(50.0, ("tulip", 1.2), ("sunflower", 3.0), rose=10, tulip=20, daisy=1))
