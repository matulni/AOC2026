from itertools import product
from pathlib import Path


def press(value: int, code: str) -> int:
    a = int(code)
    return a if value == 0 else value * 10 + a


def mul(value: int, code: str) -> int:
    a = int(code)
    return value * a


def div(value: int, code: str) -> int:
    a = int(code)
    return value // a


def rep(value: int, code_a: str, code_b: str) -> int:
    a, b = int(code_a), int(code_b)
    new_value = 0
    i = 1
    while True:
        reminder = value % 10
        value = value // 10
        new_number = reminder if reminder != a else b
        new_value += new_number * i
        i *= 10
        if value == 0:
            return new_value


def oct_(value: int) -> int:
    return int(oct(value)[2:])


def bksp(value: int) -> int:
    return value // 10


def transform(value: int, code: str) -> int:
    match list(code):
        case ["[", a, "]"]:
            return press(value, a)
        case ["[", "*", a, "]"]:
            return mul(value, a)
        case ["[", "/", a, "]"]:
            return div(value, a)
        case ["[", a, "-", ">", b, "]"]:
            return rep(value, a, b)
        case ["[", "o", "c", "t", "]"]:
            return oct_(value)
        case ["[", "b", "k", "s", "p", "]"]:
            return bksp(value)
        case _:
            raise ValueError(f"Invalid command: {code}")


def part_1(data: list[str]) -> int:
    unique_values: set[int] = set()

    for perm in product(data, repeat=3):
        value = 0
        for code in perm:
            value = transform(value, code)
            unique_values.add(value)

    return sum(unique_values)


def part_2(data: list[str]) -> int:
    max_value = 10_000
    unique_values: set[int] = set()
    untested_values = {0}

    while untested_values:
        value = untested_values.pop()
        for op in data:
            new_value = transform(value, op)
            if new_value not in unique_values and new_value < max_value:
                unique_values.add(new_value)
                untested_values.add(new_value)

    return sum(unique_values)


if __name__ == "__main__":
    fname = Path("../data/day05.txt")

    with fname.open() as f:
        data = f.readline().rstrip("\n").split(" ")

    answer_1 = part_1(data)
    answer_2 = part_2(data)
    print(answer_1)
    print(answer_2)
