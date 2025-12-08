file_path = "input.txt"

with open(file_path, "r") as file:
    lines = file.readlines()

s_line = lines[0].strip()
s_index = s_line.find('S')
indexes = set([s_index])
timeline_count = 0

def part_1():
    global indexes

    split_count = 0

    for i in range(2, len(lines), 2):
        line = lines[i].strip()

        new_indexes = set()

        for index in indexes:
            if line[index] == "^":
                split_count += 1
                new_indexes.add(index-1)
                new_indexes.add(index+1)
            else:
                new_indexes.add(index)

        indexes = new_indexes

    return split_count


def part_2b():
    beams = [{"i": s_index, "count": 1}]

    for i in range(2, len(lines), 2):
        line = lines[i].strip()

        new_beams = []

        for beam in beams:
            index = beam["i"]
            count = beam["count"]

            if line[index] == "^":
                plus_index = None
                minus_index = None

                # Checking if indexes exist in array of dicts
                for i_dict, item_dict in enumerate(new_beams):
                    if item_dict.get("i") == (index - 1):
                        minus_index = i_dict
                    if item_dict.get("i") == (index + 1):
                        plus_index = i_dict

                if plus_index:
                    new_beams[plus_index]["count"] = new_beams[plus_index]["count"] + count
                else:
                    new_beams.append({"i": index + 1, "count": count})

                if minus_index:
                    new_beams[minus_index]["count"] = new_beams[minus_index]["count"] + count
                else:
                    new_beams.append({"i": index - 1,  "count": count})
            else:
                new_beams.append(beam)

        beams = new_beams

    timelines = 0

    for beam in beams:
        timelines += beam["count"]

    return timelines


def traverse(row, col):
    global timeline_count
    if row >= len(lines) - 1:
        timeline_count += 1
        return

    line = lines[row].strip()
    if col < 0 or col >= len(line):
        return  # Out of bounds
    if line[col] == "^":
        traverse(row + 2, col -1)
        traverse(row + 2, col + 1)
    else:
        traverse(row + 2, col)

# Exponential approach - DOES NOT WORK
def part_2():
    global timeline_count
    # Cancelled after 50 mins of running !!! way too long but should work
    traverse(2, s_index)


# print(part_1())
print(part_2b())

    