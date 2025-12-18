import math

file_path = "test.txt"

with open(file_path, "r") as file:
    lines = file.readlines()

coordinates = []

for line in lines:
    cr_str = line.strip().split(",")
    cr_int = []

    coordinates.append({"col": int(cr_str[0]), "row": int(cr_str[1])})



max_c = max(coordinates, key=lambda d: d['col'])['col']
max_r = max(coordinates, key=lambda d: d['row'])['row']

def find_tiles_close_to(row: int, col: int):
    closest = coordinates[0]

    for i in range(1, len(coordinates)):
        if abs(row - coordinates[i]["row"]) + abs(col - coordinates[i]["col"]) < abs(row - closest["row"]) + abs(col - closest["col"]):
            closest = coordinates[i]
    
    return closest

def area(p1: dict, p2: dict):
    return (abs(p1["row"] - p2["row"]) +1) * (abs(p1["col"] - p2["col"])+1)


def part_1():
    nw = find_tiles_close_to(0, 0)
    ne = find_tiles_close_to(0, max_c)
    se = find_tiles_close_to(max_r, max_c)
    sw = find_tiles_close_to(max_r, 0)

    areas = [area(nw, ne), area(nw, se), area(nw, sw), area(ne, se), area(ne, sw), area(se, sw)]
    print(areas)
    return max(areas)


def find_point_in_area(max_row, min_row, max_col, min_col):
    for c in coordinates:
        if c["col"] <= max_col and c["col"] >= min_col and c["row"] <= max_row and c["row"] >= min_row:
            return True
    return False

def is_point_in_perimeter(row, col, orientation):
    if orientation == "nw":
        return find_point_in_area(row, 0, col, 0)
    elif orientation == "ne":
        return find_point_in_area(row, 0, max_c, col)
    elif orientation == "se":
        return find_point_in_area(max_r, row, max_c, col)
    elif orientation == "sw":
        return find_point_in_area(max_r, row, col, 0)
    
    print("❌ SHOULD NOT GET HERE ❌")
    return False



def part_2():
    max_area = 0
    for x in range(0, len(coordinates) - 1):
        for y in range(x + 1, len(coordinates)):
            p1 = coordinates[x]
            p2 = coordinates[y]

            a = area(p1, p2)
   
            # rectangles that are "lines" are always in perimeter by definition
            if (p1["col"] == p2["col"] or p1["row"] == p2["row"]) and max_area < a:
                max_area = a
            else:
                nw = {"col": min(p1["col"], p2["col"]), "row": min(p1["row"], p2["row"])}
                ne = {"col": max(p1["col"], p2["col"]), "row": min(p1["row"], p2["row"])}
                se = {"col": max(p1["col"], p2["col"]), "row": max(p1["row"], p2["row"])}
                sw = {"col": min(p1["col"], p2["col"]), "row": max(p1["row"], p2["row"])}
                if is_point_in_perimeter(nw["row"], nw["col"], "nw") and is_point_in_perimeter(ne["row"], ne["col"], "ne") and is_point_in_perimeter(se["row"], se["col"], "se") and is_point_in_perimeter(sw["row"], sw["col"], "sw") and max_area < a:
                    max_area = a

    return max_area

print(max_c, max_r)
print(part_2())




