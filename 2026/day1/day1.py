from collections import Counter

from util.util import timeit


@timeit
def calculate_score_pt1(test: bool) -> int:
    if test:
        file = open("test.txt", "r")
    else:
        file = open("input.txt", "r")

    numbers = [int(line) for line in file]
    top_three = Counter(numbers).most_common(3)

    return top_three[0][0] * top_three[1][0] * top_three[2][0]


@timeit
def calculate_score_pt2(test: bool) -> int:
    if test:
        file = open("test.txt", "r")
    else:
        file = open("input.txt", "r")

    numbers = [int(line) for line in file]
    bottom_three = Counter(numbers).most_common()[::-1][:3]

    return bottom_three[0][0] * bottom_three[1][0] * bottom_three[2][0]


if __name__ == '__main__':
    assert calculate_score_pt1(test=True) == 186276
    score = calculate_score_pt1(test=False)
    print(f'Score: {score}')

    assert calculate_score_pt2(test=True) == 193050
    score = calculate_score_pt2(test=False)
    print(f'Score: {score}')