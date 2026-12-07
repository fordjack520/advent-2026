LOC = {
    'r': 0,
    'o': 1,
    'y': 2,
    'g': 3,
    'b': 4,
    'v': 5
}

N_STATES = len(LOC)

pattern = {
    start: {
        end: ((LOC[end] + N_STATES) - LOC[start]) % N_STATES if start != end else N_STATES for end in LOC.keys()
    } for start in LOC.keys()
}

def robot_dist(str_in: str):
    n_moves = len(str_in)
    location = 'r'
    dist = 0

    for i, char in enumerate(str_in):
        if char not in LOC.keys():
            continue
        dist += pattern[location][char]
        location = char

        # if i == n_moves - 1:
        #     dist += pattern[location][char]

    return dist

def transform_str(str_in: str):
    sort_order = "rvbgyo"
    order_map = {char: index for index, char in enumerate(sort_order)}

    sorted_str = "".join(
        sorted(str_in, key=lambda c: order_map.get(c, len(sort_order)))
    )

    return sorted_str

def transform_and_dist(str_in: str):
    sorted_str = transform_str(str_in)
    sorted_dist = robot_dist(sorted_str)

    return sorted_dist


if __name__ == "__main__":
    with open("inputs/day02.txt", 'r') as f:
        input_str = f.readline()

    test_strs = ['roygbv', 'vbgyor', 'vvvvvv']
    test_dist = [robot_dist(pat) for pat in test_strs]
    test_exps = [11, 30, 35]

    for dist, expected in zip(test_dist, test_exps):
        assert dist == expected, f"Expected {expected}, got {dist}"

    print(f"Robot travels {robot_dist(input_str)}")

    test_strs = ['vrvbvg', 'groovyyoyo', 'roygbvroygbvroygbv']
    test_dist = [transform_and_dist(pat) for pat in test_strs]
    test_exps = [33, 55, 103]

    for dist, expected in zip(test_dist, test_exps):
        assert dist == expected, f"Expected {expected}, got {dist}"

    print(f"New distance: {transform_and_dist(input_str)}")