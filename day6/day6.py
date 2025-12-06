file_path = "input.txt"
with open(file_path, "r") as file:
    lines = file.readlines()

operators = []
operators = lines[-1].split()

def part_1():
    operands = []
    for i in range(0, len(lines) - 1):
        operands.append(lines[i].split())

    grand_total = 0

    for i in range(0, len(operators)):
        sub_total = 0

        if operators[i] == "+":
            for j in range(0, len(operands)):
                sub_total += int(operands[j][i])
        else:
            sub_total = 1
            for j in range(0, len(operands)):
                sub_total *= int(operands[j][i])
        
        grand_total += sub_total

    return grand_total

def part_2():
    operator_i = 0
    grand_total = 0
    operands = []

    clean_lines = []

    for i in range(0, len(lines) - 1):
        clean_lines.append(lines[i].rstrip('\n'))

    for c in range(0, len(clean_lines[0])):
        operand = 0
        number_found = False

        for r in range(0, len(clean_lines)):
            if clean_lines[r][c] != " ":
                # if r == 2 and c == 14:
                #     print(clean_lines[r][c] )
                operand = operand*10 + int(clean_lines[r][c])
                number_found = True
        
        if operand != 0:
            operands.append(operand)

        if not number_found or c == (len(clean_lines[0]) - 1):
            # we are done with this group
            if operators[operator_i] == "+":
                for o in operands:
                    grand_total += o
            else:
                sub_total = 1
                for o in operands:
                    sub_total *= o
                grand_total += sub_total 
            
            operator_i += 1
            operands = []


    return grand_total
        
print(part_2())
