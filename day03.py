import textwrap


def count_squares(str_in: str, rotate=False):
    n_squares = 0
    lines = str_in.split()

    n_lines = len(lines)
    n_cols = len(lines[0])

    for j, line in enumerate(lines[:-1]):
        for k, char in enumerate(line[:-1]):
            if char == "#":
                window_dim = min(n_cols - k, n_lines - j)
                for window in range(1, window_dim):
                    if (
                        char == line[k + window]
                        and line[k + window] == lines[j + window][k]
                        and lines[j + window][k] == lines[j + window][k + window]
                    ):
                        n_squares += 1

    return n_squares


if __name__ == "__main__":
    test_maps = [
        textwrap.dedent("""\
        #...#
        .....
        .....
        .....
        #...#
    """),
        textwrap.dedent("""\
        .#..#
        .....
        .....
        .#..#
        .....
    """),
        textwrap.dedent("""\
        .....
        .....
        .##..
        .##..
        .....
    """),
        textwrap.dedent("""\
        #.###
        .##.#
        ##.##
        .#.#.
        .##.#
    """),
        textwrap.dedent("""\
        #..#
        .##.
        .##.
        #..#
    """),
        textwrap.dedent("""\
        #...#
        .....
        ..#.#
        .....
        #.#.#
    """),
        textwrap.dedent("""\
        #...#..
        .......
        ..#...#
        .......
        #...#..
        .......
        ..#...#
    """),
        textwrap.dedent("""\
        .##..
        .##.#
        .....
        #.##.
        ..##.
    """),
        textwrap.dedent("""\
        #.#.#
        .....
        #.#.#
        .....
        #.#.#
    """),
        textwrap.dedent("""\
        #####
        #####
        #####
        #####
        #####
    """),
    ]

    test_sqct = [1, 1, 1, 1, 2, 2, 2, 2, 5, 30]

    for map, expected in zip(test_maps, test_sqct):
        count = count_squares(map)
        assert count == expected, f"Expected {expected}, got {count}"

    with open("inputs/day03.txt", "r") as f:
        input_str = f.read()

    print(f"Map contains {count_squares(input_str)} squares")

    test_maps = [
        textwrap.dedent("""\
        #...#
        .....
        .....
        .....
        #...#
    """),
        textwrap.dedent("""\
        .#...
        ....#
        .....
        #....
        ...#.
    """),
        textwrap.dedent("""\
        ..#..
        .....
        #...#
        .....
        ..#..
    """),
        textwrap.dedent("""\
        ....#..
        .......
        #......
        .......
        ......#
        .......
        ..#....
    """),
        textwrap.dedent("""\
        #..#..#
        .......
        .......
        #..#..#
        .......
        .......
        #..#..#
    """),
        textwrap.dedent("""\
        ..#....
        ....#..
        .#....#
        ...#...
        #....#.
        ..#....
        ....#..
    """),
        textwrap.dedent("""\
        #.###
        .##.#
        ##.##
        .#.#.
        .##.#
    """),
        textwrap.dedent("""\
        #######
        #######
        #######
        #######
        #######
        #######
        #######
    """),
    ]

    test_sqct = [1, 1, 1, 1, 6, 6, 5, 196]

    for map, expected in zip(test_maps, test_sqct):
        count = count_squares(map, rotate=True)
        assert count == expected, f"Expected {expected}, got {count}"

    print(
        f"With rotations, map contains {count_squares(input_str, rotate=True)} squares"
    )
