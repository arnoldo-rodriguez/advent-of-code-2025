file_path = "input.txt"
with open(file_path, "r") as file:
    lines = file.readlines()


banks = [line.strip() for line in lines]


def find_max_number_after(bank: str, s: int, e: int):
    max = bank[s]
    i = s
    for b in range(s, e):
        if bank[b] > max:
            max = bank[b]
            i = b
    return max, i


max_joltages = []

for bank in banks:
    first_digit, i_12 = find_max_number_after(bank, 0, len(bank) - 11)
    second_digit, i_11 = find_max_number_after(bank, i_12 + 1, len(bank) - 10)
    third_digit, i_10 = find_max_number_after(bank, i_11 + 1, len(bank) - 9)
    fourth_digit, i_9 = find_max_number_after(bank, i_10 + 1, len(bank) - 8)
    fifth_digit, i_8 = find_max_number_after(bank, i_9 + 1, len(bank) - 7)
    sixth_digit, i_7 = find_max_number_after(bank, i_8 + 1, len(bank) - 6)
    seventh_digit, i_6 = find_max_number_after(bank, i_7 + 1, len(bank) - 5)
    eighth_digit, i_5 = find_max_number_after(bank, i_6 + 1, len(bank) - 4)
    ninth_digit, i_4 = find_max_number_after(bank, i_5 + 1, len(bank) - 3)
    tenth_digit, i_3 = find_max_number_after(bank, i_4 + 1, len(bank) - 2)
    eleventh_digit, i_2 = find_max_number_after(bank, i_3 + 1, len(bank) - 1)
    twelfth_digit, i_1 = find_max_number_after(bank, i_2 + 1, len(bank))

    max_joltages.append(
        int(first_digit) *    100000000000
        + int(second_digit) * 10000000000
        + int(third_digit) *  1000000000
        + int(fourth_digit) * 100000000
        + int(fifth_digit) *  10000000
        + int(sixth_digit) *  1000000
        + int(seventh_digit) *100000
        + int(eighth_digit) * 10000
        + int(ninth_digit) *  1000
        + int(tenth_digit) *  100
        + int(eleventh_digit) * 10
        + int(twelfth_digit)
    )


sum_max_joltages = sum(max_joltages)
print(f"Sum of max joltages: {sum_max_joltages}")
