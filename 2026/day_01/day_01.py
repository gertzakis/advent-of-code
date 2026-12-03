from collections import Counter


def count_common_ids(data: list) -> dict:

    counts = Counter(data)
    most_common_result = least_common_result = 1

    # Multiply the most common in the counter.
    for k in counts.most_common(3):
        most_common_result *= k[0]

    # Multiply the lease common items of the counter.
    for k in counts.most_common()[-3:]:
        least_common_result *= k[0]

    print(most_common_result)
    print(least_common_result)


if __name__ == "__main__":
    with open("input.txt") as f:
        data = [int(x) for x in f.readlines()]

    count_common_ids(data)
