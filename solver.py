import copy

def rotate(grid):
    return [list(row) for row in zip(*grid[::-1])]


def flip_horizontal(grid):
    return [row[::-1] for row in grid]


def identity(grid):
    return copy.deepcopy(grid)


# فكرة بسيطة: نحاول عدة transformations
def solve_task(grid):
    transformations = [
        identity,
        rotate,
        flip_horizontal
    ]

    # نحاول أول transformation تنطبق
    for t in transformations:
        try:
            return t(grid)
        except:
            continue

    return grid