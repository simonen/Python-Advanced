def get_magic_triangle(n):
    triangle = [[1], [1, 1]]
    for _ in range(n - 2):
        curr_base = triangle[-1]
        next_base = [1]
        for j in range(len(curr_base)):
            next_base.append(sum(curr_base[j: j + 2]))

        triangle.append(next_base)

    return triangle