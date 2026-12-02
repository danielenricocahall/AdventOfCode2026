from collections import Counter

def most_common_ids(list_of_ids: list[int]) -> list[int]:
    counter = Counter(list_of_ids)
    return list(map(lambda x: x[0], counter.most_common()))

def least_common_ids(list_of_ids: list[int]) -> list[int]:
    return list(reversed(most_common_ids(list_of_ids)))

def compute_product(common_ids: list[int], k: int) -> int:
    from math import prod

    return prod(common_ids[0:k])
if __name__ == '__main__':
    with open('./puzzle.txt') as fp:
        puzzle = list(map(lambda x: int(str.strip(x)), fp.readlines()))
    most_common = most_common_ids(puzzle)
    least_common = least_common_ids(puzzle)
    computed_product_most_common = compute_product(most_common, 3)
    computed_product_least_common = compute_product(least_common, 3)

    print(computed_product_most_common)
    print(computed_product_least_common)

