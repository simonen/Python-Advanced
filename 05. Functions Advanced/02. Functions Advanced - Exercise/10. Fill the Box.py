def fill_the_box(*args) -> str:
    finish_index = args.index("Finish")
    items = [args[i] for i in range(finish_index)]
    b_h, b_l, b_w, *cubes = items
    box_vol = b_h * b_l * b_w
    box_vol -= sum(cubes)
    if box_vol >= 0:
        return f"There is free space in the box. You could put {box_vol} more cubes."
    return f"No more free space! You have {-box_vol} more cubes."


print(fill_the_box(2, 8, 2, 2, 1, 7, 3, 1, 5, "Finish"))
print(fill_the_box(5, 5, 2, 40, 11, 7, 3, 1, 5, "Finish"))
print(fill_the_box(10, 10, 10, 40, "Finish", 2, 15, 30))
