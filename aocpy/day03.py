from pathlib import Path
from math import sqrt

def check_square(data: list[str], i: int, j: int, k: int) -> bool:
    size = k - j
    assert size > 0

    n_rows = len(data)

    ii = i + size

    if ii < n_rows and {data[i][j], data[i][k], data[ii][j], data[ii][k]} == {'#'}:
        return True
    return False


def check_square_rotated(data: list[str], i: int, i2: int, j: int, j2: int) -> bool:
    di = i2 - i
    dj = j2 - j

    n_rows = len(data)
    n_cols = len(data[0])

    p1 = (i, j)
    p2 = (i2, j2)
    p3 = (i + dj, j - di)
    p4 = (i2 + dj, j2 - di)

    for p in [p1, p2, p3, p4]:
        x, y = p
        if x < 0 or y < 0 or x >= n_rows or y >= n_cols:
            return False
        if data[x][y] != '#':
            return False
    return True


if __name__ == "__main__":
    fname = Path("../data/day03.txt")


    with fname.open() as f:
        data = [line.split('\n')[0] for line in f.readlines()]#.split('')

    n_rows = len(data)
    n_cols = len(data[0])

    answer_1 = 0

    for i in range(n_rows):
        for j in range(n_cols):
            for k in range(j+1, n_cols):
                if check_square(data, i, j, k):
                    answer_1 += 1

    print(answer_1)

    answer_2 = 0

    for i in range(n_rows):
        for j in range(n_cols):
            for i2 in range(i, n_rows):
                for j2 in range(j+1, n_cols):
                    if check_square_rotated(data, i, i2, j, j2):
                        answer_2 += 1

    print(answer_2)
