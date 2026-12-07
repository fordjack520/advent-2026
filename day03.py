import textwrap

def count_squares(str_in: str):
    n_squares = 0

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

    for map, count in zip(test_maps, test_sqct):
        assert count_squares(map) == count, (
            f"Expected {count}, got {count_squares(map)}"
        )

    with open("inputs/day03.txt", "r") as f:
        input_str = f.read()

    print(f"Map contains {count_squares(input_str)} squares")
