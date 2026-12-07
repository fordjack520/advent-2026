def count_instructions(str_in: str):
    n_inst = 0
    return n_inst

if __name__ == "__main__":

    test_bars = ["rgbrgbrgbr", "?rv", "o??v???y", "??bg?v??", "??b?????", "???"]
    test_vals = [3, 2, 5, 4, 1, 1]

    for barcode, expected in zip(test_bars, test_vals):
        count = count_instructions(barcode)
        assert expected == count, f"For barcode {barcode}, expected {expected}, got {count}"

    with open("inputs/day04.txt", 'r') as f:
        input_strs = [line.rstrip("\n") for line in f]

    counts = [count_instructions(line) for line in input_strs]

    total_instructions = sum(counts)

    print(f"Requires {total_instructions} instructions")