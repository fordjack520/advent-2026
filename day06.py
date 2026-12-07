def find_middle(conn_list: list[str]):

    return 0

if __name__ == "__main__":
    test_conns = [ "7-8", "6-9,8", "1-4,6", "5-7,6,2", "9-2,4", "3-1", "8-3" ]
    test_expid = 6
    test_locid = find_middle(test_conns)

    assert test_locid == test_expid, f"Expected {test_expid}, got {test_locid}"

    with open("inputs/day06.txt", 'r') as f:
        input_conns = [line.rstrip("\n") for line in f]

    middle_id = find_middle(input_conns)
    print(f"Light {middle_id} is in middle")