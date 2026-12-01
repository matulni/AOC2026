from collections.abc import Callable
from typing import NamedTuple
from pathlib import Path

type Value = int
type Reps = int
type Rank = list[Entry]
type Comparator = Callable[[Entry, Entry], bool]


class Entry(NamedTuple):
    value: Value
    reps: Reps


def count(data: list[Value]) -> dict[Value, Reps]:
    counter: dict[Value, Reps] = {}
    for val in data:
        counter[val] = counter.get(val, 0) + 1
    return counter


def _compute_rank_position(
    rank: Rank, new_entry: Entry, comparator: Comparator
) -> int | None:
    for i, entry in enumerate(rank):
        if comparator(new_entry, entry):
            return i
    return None


def compute_rank(
    counter: dict[Value, Reps], rank_len: int, comparator: Comparator
) -> Rank:
    rank: list[Entry] = []
    for val, reps in counter.items():
        entry = Entry(val, reps)
        if len(rank) < rank_len:
            rank.append(entry)
        else:
            pos = _compute_rank_position(rank, entry, comparator)
            if pos is not None:
                rank[pos], rank[pos + 1 :] = entry, rank[pos:-1]
    return rank


def compute_answer(rank: Rank) -> int:
    res = 1
    for entry in rank:
        res *= entry.value
    return res


def comparator_part_1(e1: Entry, e2: Entry) -> bool:
    return e1.reps > e2.reps


def comparator_part_2(e1: Entry, e2: Entry) -> bool:
    return e1.reps < e2.reps


if __name__ == "__main__":
    fname = Path("../data/day01.txt")

    with fname.open() as f:
        data = list(map(int, f.readlines()))

    data = list(map(int, data))
    rank_len = 3

    counter = count(data)

    for i, comparator in enumerate([comparator_part_1, comparator_part_2]):
        rank = compute_rank(counter, rank_len, comparator)
        answer = compute_answer(rank)
        print(f"Part {i + 1}, answer: {answer}")
