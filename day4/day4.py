file_path = "input.txt"
with open(file_path, "r") as file:
    lines = file.readlines()


rows = [line.strip() for line in lines]
copy_rows = rows.copy()


def count_paper_around(rows, row, col):
    last_row = len(rows) - 1
    last_col = len(rows[row]) - 1
    count = 0

    if row > 0:
        # 0x0
        # 000
        # 000
        if rows[row - 1][col] == "@":
            count += 1
        if col > 0:
            # x00
            # 000
            # 000
            if rows[row - 1][col - 1] == "@":
                count += 1
        if col < last_col:
            # 00x
            # 000
            # 000
            if rows[row - 1][col + 1] == "@":
                count += 1
    if row < last_row:
        # 000
        # 000
        # 0x0
        if rows[row + 1][col] == "@":
            count += 1
        if col > 0:
            # 000
            # 000
            # x00
            if rows[row + 1][col - 1] == "@":
                count += 1
        if col < last_col:
            # 000
            # 000
            # 00x
            if rows[row + 1][col + 1] == "@":
                count += 1
    if col > 0:
        # 000
        # x00
        # 000
        if rows[row][col - 1] == "@":
            count += 1
    if col < last_col:
        # 000
        # 00x
        # 000
        if rows[row][col + 1] == "@":
            count += 1

    return count


def part_1(current_rows, next_rows):
    roll_round_count = 0
    for row in range(len(current_rows)):
        for col in range(len(current_rows[row])):
            if current_rows[row][col] == "@":
                count = count_paper_around(current_rows, row, col)
                if count < 4:
                    roll_round_count += 1
                    str_list = list(next_rows[row])
                    str_list[col] = "X"
                    next_rows[row] = "".join(str_list)

    return roll_round_count


def part_2():
    accessible_rolls = 0
    current_rows = rows.copy()
    next_rows = rows.copy()

    while True:
        roll_round_count = part_1(current_rows, next_rows)
        if roll_round_count == 0:
            break
        current_rows = next_rows.copy()
        accessible_rolls += roll_round_count

    return accessible_rolls


accessible_rolls = part_2()

print(accessible_rolls)


# sum_max_joltages = sum(max_joltages)
# print(f"Sum of max joltages: {sum_max_joltages}")
