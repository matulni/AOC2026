from pathlib import Path

type DistanceMap = dict[tuple[str, str], int]


def compute_distance_map(order: str) -> DistanceMap:
    distances: DistanceMap = {}
    for i, c1 in enumerate(order):
        for j, c2 in enumerate(order[i:]):
            distances[(c1, c2)] = j
            distances[(c2, c1)] = len(order) - j

    return distances


def count_distance(program: str, distances: DistanceMap) -> int:
    answer = 0
    for c1, c2 in zip(program[:-1], program[1:], strict=True):
        answer += distances[(c1, c2)]

    return answer


if __name__ == "__main__":
    fname = Path("../data/day02.txt")

    order = "roygbv"

    with fname.open() as f:
        data = f.readline().split()[0]

    program = "r" + data

    distances = compute_distance_map(order)

    answer_1 = count_distance(program, distances)
    print(f"Part 1: {answer_1}")

    # optimal ordering:
    # r -> v -> b -> g -> y -> o
    optimal_order = order[0] + order[1:][::-1]
    sorted_program = "".join(sorted(program, key=optimal_order.index))
    answer_2 = count_distance(sorted_program, distances)
    print(f"Part 2: {answer_2}")

    ### O(N) solution for part 2, instead of O(NlogN)
    ocurrences: dict[str, int] = {}
    for c in program:
        ocurrences[c] = ocurrences.get(c, 0) + 1

    reduced_optimal_order = "".join(c for c in optimal_order if c in ocurrences)

    answer_2_ON = 0
    for c in reduced_optimal_order:
        answer_2_ON += max(ocurrences.get(c, 0) - 1, 0) * distances[(c, c)]
    answer_2_ON += count_distance(reduced_optimal_order, distances)

    assert answer_2 == answer_2_ON
