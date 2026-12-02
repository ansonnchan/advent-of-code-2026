from collections import Counter
from pathlib import Path


def multiply_ids(id_counts):
    answer = 1

    for value, frequency in id_counts:
        answer *= value

    return answer


def part_one(ids):
    """Multiply the three most common IDs."""
    counts = Counter(ids)
    three_most_common = counts.most_common(3)

    print(three_most_common)

    return multiply_ids(three_most_common)


def part_two(ids):
    """Multiply the three least common IDs."""
    counts = Counter(ids)

    # most_common() returns highest to lowest, so take the last three.
    three_least_common = counts.most_common()[-3:]

    print(three_least_common)

    return multiply_ids(three_least_common)


if __name__ == "__main__":
    input_path = Path(__file__).with_name("input.txt")

    ids = [
        int(line)
        for line in input_path.read_text().splitlines()
        if line
    ]

    print("Part One:", part_one(ids))
    print("Part Two:", part_two(ids))