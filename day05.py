def sum_in_three(str_microwave: str):
    count = 0
    return count

if __name__ == "__main__":
    test_mic = "[9] [*9] [/2] [1->9] [oct] [bksp]"
    test_exp = 4268

    test_cnt = sum_in_three(test_mic)
    assert test_cnt == test_exp, f"Expected {test_exp}, got {test_cnt}"

    with open("inputs/day05.txt", 'r') as f:
        input_mic = f.readline().rstrip("\n")

    total_num = sum_in_three(input_mic)
    print(f"Sum of all reachable numbers: {total_num}")