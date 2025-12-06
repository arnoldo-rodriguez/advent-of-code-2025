import math

file_path = "input.txt"
with open(file_path, "r") as file:
    data = file.read().strip()

# Parse input into pairs of (start, end) numbers
pairs = []
# Split by comma to get each pair
pair_strings = data.split(",")
for pair_string in pair_strings:
    # Split by dash to get start and end
    start, end = pair_string.split("-")
    pairs.append((int(start), int(end)))

invalid_ids = []


def part_1():
    for start, end in pairs:
        int_start = int(start)
        int_end = int(end)
        for i in range(int_start, int_end + 1):
            str_i = str(i)
            length = len(str_i)
            if length % 2 == 0:
                half_len = int(length / 2)
                if str_i[:half_len] == str_i[half_len:]:
                    invalid_ids.append(i)
                    print(f"Invalid ID found: {i}")


def part_2():
    for start, end in pairs:
        int_start = int(start)
        int_end = int(end)
        for i in range(int_start, int_end + 1):
            str_i = str(i)
            length = len(str_i)
            # Looping through potential multiples
            for j in range(1, length // 2 + 1):
                # Only check for actual multiples
                if length % j == 0:
                    
                    # multiple 'j' found lets compare
                    chunks = [str_i[k:k+j] for k in range(0, length, j)]
                    # print("chunks", chunks)

                    if all(c == chunks[0] for c in chunks[1:]):
                        print("Potential invalid ID found:", i)
                        invalid_ids.append(i)
                        break

            


part_2()

# Sum up all invalid IDs
sum_invalid_ids = sum(invalid_ids)
print(f"Sum of all invalid IDs: {sum_invalid_ids}")
