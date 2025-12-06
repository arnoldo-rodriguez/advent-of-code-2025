import math

file_path = "input.txt"
with open(file_path, "r") as file:
    lines = file.readlines()


def parse_line(line):
    stripped_line = line.strip()
    return {
        "direction": 1 if stripped_line[0] == "R" else -1,
        "steps": int(stripped_line[1:]),
    }


parsed_combinations = [parse_line(line) for line in lines]


def part1():
    start = 50
    zero_count = 0

    for combination in parsed_combinations:
        start += combination["direction"] * combination["steps"]
        start = start % 100
        if start == 0:
            zero_count += 1
    print("Part 1 - zeros:", zero_count)


def part2():
    start = 50
    zero_count = 0

    for combination in parsed_combinations:
        direction = combination["direction"]
        steps = combination["steps"]

        if direction == 1:
            zero_count += math.floor((start + steps) / 100)
        else:
            if steps >= start:
                zero_count += math.floor(abs(steps - start) / 100)

                if start != 0:
                    zero_count += 1


        start += direction * steps
        start = start % 100

    print("Part 2 - zeros:", zero_count)


part2()
