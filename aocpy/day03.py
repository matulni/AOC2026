from abc import ABC
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path
from typing import NamedTuple


@dataclass
class SolutionABC(ABC):
    data: list[str]

    @property
    def n_rows(self) -> int:
        return len(self.data)

    @property
    def n_cols(self) -> int:
        return len(self.data[0])


@dataclass
class Solution1(SolutionABC):
    """Naive solution"""

    def check_square(self, i: int, j: int, k: int) -> bool:
        size = k - j
        assert size > 0

        ii = i + size

        if ii < self.n_rows and {
            self.data[i][j],
            self.data[i][k],
            self.data[ii][j],
            self.data[ii][k],
        } == {"#"}:
            return True
        return False

    def check_square_rotated(self, i: int, i2: int, j: int, j2: int) -> bool:
        di = i2 - i
        dj = j2 - j

        p1 = (i, j)
        p2 = (i2, j2)
        p3 = (i + dj, j - di)
        p4 = (i2 + dj, j2 - di)

        for p in [p1, p2, p3, p4]:
            x, y = p
            if x < 0 or y < 0 or x >= self.n_rows or y >= self.n_cols:
                return False
            if self.data[x][y] != "#":
                return False
        return True

    def answer_part1(self) -> int:
        answer = 0
        for i in range(self.n_rows):
            for j in range(self.n_cols):
                for k in range(j + 1, self.n_cols):
                    if self.check_square(i, j, k):
                        answer += 1
        return answer

    def answer_part2(self) -> int:
        answer = 0
        for i in range(self.n_rows):
            for j in range(self.n_cols):
                for i2 in range(i, self.n_rows):
                    for j2 in range(j + 1, self.n_cols):
                        if self.check_square_rotated(i, i2, j, j2):
                            answer += 1
        return answer


class Point(NamedTuple):
    i: int
    j: int


@dataclass
class Solution2(SolutionABC):
    def find_positions(self) -> set[Point]:
        return {
            Point(i, j)
            for i, line in enumerate(self.data)
            for j, c in enumerate(line)
            if c == "#"
        }

    def is_square(self, p1: Point, p2: Point, positions: set[Point]) -> bool:
        di = p2.i - p1.i
        dj = p2.j - p1.j
        p3 = Point(p1.i + dj, p1.j - di)
        p4 = Point(p2.i + dj, p2.j - di)

        for p in [p3, p4]:
            x, y = p
            if x < 0 or y < 0 or x >= self.n_rows or y >= self.n_cols:
                return False
            if p not in positions:
                return False
        return True

    def count_squares(self, filter_function: Callable[[Point, Point], bool]) -> int:
        positions = self.find_positions()
        answer = 0
        for p1 in positions:
            for p2 in filter(lambda p: filter_function(p1, p), positions):
                if self.is_square(p1, p2, positions):
                    answer += 1
        return answer

    def answer_part1(self) -> int:
        return self.count_squares(lambda p1, p2: p2.i == p1.i and p2.j > p1.j)

    def answer_part2(self) -> int:
        return self.count_squares(lambda p1, p2: p2.i > p1.i and p2.j >= p1.j)


if __name__ == "__main__":
    fname = Path("../data/day03.txt")

    with fname.open() as f:
        data = [line.split("\n")[0] for line in f.readlines()]

    solution_1 = Solution1(data)
    solution_2 = Solution2(data)

    print(solution_1.answer_part1())
    # print(solution_1.answer_part2()) ## Too slow!

    print(solution_2.answer_part1())
    print(solution_2.answer_part2())
