from util.util import timeit


def detect_shortest_pattern(barcode: str) -> int:
    n = len(barcode)
    for i in range(1, n + 1):
        pattern = barcode[:i]
        # Repeat pattern enough times to cover length n, then slice to exact length
        if (pattern * ((n // i) + 1))[:n] == barcode:
            return len(pattern)
    return len(barcode)


def generate_all_combinations(pattern: str, chars: list[str]) -> list[str]:
    if '?' not in pattern:
        return [pattern]

    results = []
    for char in chars:
        # Replace only the first occurrence of '?' and continue recursively
        next_pattern = pattern.replace('?', char, 1)
        results.extend(generate_all_combinations(next_pattern, chars))

    return results


def find_shortest_pattern(barcode: str):
    n = len(barcode)

    # Test every possible pattern length shorter than the entire string
    for length in range(1, n):
        pattern = []
        valid_pattern = True

        for offset in range(length):
            # Find every character that falls into this slot of the repeating pattern
            slice_chars = barcode[offset::length]
            known = set(slice_chars) - {'?'}

            if len(known) > 1:
                # Two different known characters occupy the same pattern slot
                valid_pattern = False
                break
            elif len(known) == 1:
                # Only one known character so this slot is forced to be that character
                pattern.append(next(iter(known)))
            else:
                # Only '?' in this slot so any character is valid here
                pattern.append('?')

        if valid_pattern:
            base_pattern = "".join(pattern)
            return base_pattern

    return barcode


@timeit
def calculate_score_pt1(test: bool) -> int:
    if test:
        file = open("test.txt", "r")
    else:
        file = open("input.txt", "r")

    score = 0
    for line in file:
        barcode = line.strip()

        distinct_chars = set(barcode)
        if '?' not in distinct_chars:
            score += detect_shortest_pattern(barcode)
        elif distinct_chars == set('?'):
            score += 1
        else:
            distinct_chars.remove('?')
            candidates = generate_all_combinations(barcode, list(distinct_chars))
            min_score = len(barcode)
            for candidate in candidates:
                cur_score = detect_shortest_pattern(candidate)
                if cur_score < min_score:
                    min_score = cur_score
            score += min_score

    return score


@timeit
def calculate_score_pt2(test: bool) -> int:
    if test:
        file = open("test2.txt", "r")
    else:
        file = open("input.txt", "r")

    barcode = ''
    for line in file:
        barcode += line.strip()

    # We don't actually need to replace all '?' just the ones that conflict
    pattern = find_shortest_pattern(barcode)

    return len(pattern)


if __name__ == '__main__':
    assert calculate_score_pt1(test=True) == 16
    score = calculate_score_pt1(test=False)
    print(f'Score: {score}')

    assert calculate_score_pt2(test=True) == 16
    score = calculate_score_pt2(test=False)
    print(f'Score: {score}')