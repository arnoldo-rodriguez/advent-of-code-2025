file_path = "input.txt"
with open(file_path, "r") as file:
    lines = file.readlines()

# class Range:
#     def __init__(self, start, end):
#         self.start = start
#         self.end = end

#     def __eq__(self, other):
#         if not isinstance(other, Range):
#             return NotImplemented
#         return self.start == other.start and self.end == other.end

#     def __lt__(self, other):
#         if not isinstance(other, Range):
#             return NotImplemented
#         return self.start < other.start


ranges = []
ingredients = []

for line in lines:
    line = line.strip()

    if "-" in line:
        tart, end = line.split("-")
        # ranges.append(Range(int(start), int(end)))
        ranges.append({"start": int(tart), "end": int(end)})
    elif line:
        ingredients.append(int(line))


def part_1():
    fresh_ingredients = 0
    for ingredient in ingredients:
        for r in ranges:
            if ingredient >= r["start"] and ingredient <= r["end"]:
                fresh_ingredients += 1
                # print(ingredient)
                break
    return fresh_ingredients


def can_merge(range1, range2):
    if range1["end"] >= range2["start"]:
        return True
    return False


def merge_ranges(range1, range2):
    # print("merging", range1, range2)
    start = range1["start"] if range1["start"] <= range2["start"] else range2["start"]
    end = range1["end"] if range1["end"] >= range2["end"] else range2["end"]

    return {"start": start, "end": end}


def count_ingredients_in_ranges(ranges):
    count = 0
    for r in ranges:
        count += r["end"] - r["start"] + 1
    return count


def part_2():
    # ingredients_set = set()
    merged_ranges = sorted(ranges, key=lambda r: r["start"])
    merged = False

    while True:
        sorted_ranges = merged_ranges.copy()

        for r in range(0, len(sorted_ranges) - 1):
            if can_merge(sorted_ranges[r], sorted_ranges[r + 1]):
                merged_ranges[r] = merge_ranges(sorted_ranges[r], sorted_ranges[r + 1])
                merged_ranges.pop(r + 1)
                merged = True
                break

        if not merged:
            break

        merged = False

    # print(merged_ranges)
    count = count_ingredients_in_ranges(merged_ranges)
    return count

    #     # for i in range(r["start"], r["end"] + 1):
    #     #     ingredients_set.add(i)
    # return len(ingredients_set)


# print("ranges", ranges)
# print("ingredients", ingredients)

print(part_2())
