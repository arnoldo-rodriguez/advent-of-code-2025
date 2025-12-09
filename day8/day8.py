import math

file_path = "input.txt"

with open(file_path, "r") as file:
    lines = file.readlines()

junction_boxes = []

for line in lines:
    line_str_list = line.strip().split(",")
    line_int_list = []
    for l in line_str_list:
        line_int_list.append(int(l))

    junction_boxes.append(line_int_list)


def measure_distances():
    distances = []
    for a in range(0, len(junction_boxes) - 1):
        for b in range(a + 1, len(junction_boxes)):
            distances.append({"p1": junction_boxes[a], "p2": junction_boxes[b], "distance": math.dist(junction_boxes[a], junction_boxes[b])})

    sorted_distances = sorted(distances, key=lambda x: x["distance"])
    return sorted_distances

def find_connection(connections, p):
    for index, connection in enumerate(connections):
        for item in connection:
            if item == p:
                return index
    
    return None


def part_1():
    distances = measure_distances()
    # print(distances)
    connections = []
    cables = 1000

    for distance in distances:
        p1 = distance["p1"]
        p2 = distance["p2"]

        p1_index = find_connection(connections, p1)
        p2_index = find_connection(connections, p2)

        # print("distance", distance, "p1_index:",p1_index, "p2_index:", p2_index, "connections", connections)

        if p1_index != None and p2_index == None:
            connections[p1_index].append(p2)
        elif p2_index != None and p1_index == None:
            connections[p2_index].append(p1)
        elif p1_index == None and p2_index == None:
            connections.append([p1, p2])
        elif p1_index != None and p2_index != None and p1_index != p2_index:
            for point in connections[p2_index]:
                if point not in connections[p1_index]:
                    connections[p1_index].append(point)

            connections.pop(p2_index)


        # Used up 1 cable
        cables -= 1

        if cables == 0:
            break

    # for connection in connections:
    #     print( connection)
    
    connection_lengths = list(map(len, connections))
    connection_lengths.sort()

    return connection_lengths[-1] * connection_lengths[-2] * connection_lengths[-3]


def part_2():
    distances = measure_distances()
    connections = []

    for distance in distances:
        p1 = distance["p1"]
        p2 = distance["p2"]

        p1_index = find_connection(connections, p1)
        p2_index = find_connection(connections, p2)

        # print("distance", distance, "p1_index:",p1_index, "p2_index:", p2_index, "connections", connections)

        if p1_index != None and p2_index == None:
            connections[p1_index].append(p2)
        elif p2_index != None and p1_index == None:
            connections[p2_index].append(p1)
        elif p1_index == None and p2_index == None:
            connections.append([p1, p2])
        elif p1_index != None and p2_index != None and p1_index != p2_index:
            for point in connections[p2_index]:
                if point not in connections[p1_index]:
                    connections[p1_index].append(point)

            connections.pop(p2_index)


        if len(connections) == 1 and len(connections[0]) == len(junction_boxes):
            return p1[0] * p2[0]

    return None


print(part_2())