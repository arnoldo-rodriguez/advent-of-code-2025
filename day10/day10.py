import math
import re
import numpy as np
import itertools
import pulp


file_path = "input.txt"

with open(file_path, "r") as file:
    lines = file.readlines()

machines = []
for line in lines:
    light_diagram = re.findall(r"\[(.*?)\]", line)[0]
    button_wirings = re.findall(r"\((.*?)\)", line)
    joltage = re.findall(r"\{(.*?)\}", line)[0].split(',')

    
    binary_lights = []
    for char in light_diagram:
        binary_lights.append(0 if char == '.' else 1)

   
    button_wirings_arr = []
    # START of part 1 only
    # for button_wiring in button_wirings:
    #     button_wirings_arr.append([int(button) for button in button_wiring.split(",")])
    # END of part 1 only

    # START of part 2 only
    for button_wiring in button_wirings:
        wirings = [int(button) for button in button_wiring.split(",")]
        binary_wirings = [0] * len(binary_lights)
        for w in wirings:
            binary_wirings[w] = 1
        button_wirings_arr.append(binary_wirings)

    joltage_arr = [int(jolt) for jolt in joltage]
    # END of part 2 only


    machines.append({"light": binary_lights, "buttons": button_wirings_arr, "joltage": joltage_arr})

def toggle(n):
    return (n + 1) % 2

def part_1():
    machines_fewest_presses = []
    for machine in machines:
        combinations = []
        buttons = machine["buttons"]
        min_presses = len(buttons)
        light = machine["light"]
        for n in range(1, len(buttons) + 1):
            combinations.append(list(itertools.combinations(buttons, n)))
        
        # for combination in combinations:
        #     print("combination", combination)
        for combination_n in combinations:
            for combination in combination_n:
                c_result = [0] * len(light)
                for button_group in combination:
                    for button in button_group:
                        c_result[button] = toggle(c_result[button])
                # print(c_result)
                # print(light)
                if c_result == light and len(combination) < min_presses:
                    min_presses = len(combination)
        machines_fewest_presses.append(min_presses)
    
    print(machines_fewest_presses)
    print(sum(machines_fewest_presses)) 

# It basically came down to a equation that translates into a matrix multiplication and using libraries to solve for that.
def part_2():
    machines_fewest_presses = 0
    for machine in machines:

        buttons = machine["buttons"]
        joltage = machine["joltage"]

        reverse = np.zeros((len(buttons[0]), len(buttons)), dtype=int)

        for i in range(0, len(buttons)):
            for n in range(0, len(buttons[i])):
                reverse[n][i] = buttons[i][n] 

        A = np.array(reverse)
        B = np.array(joltage)

        # print(A)
        # print(B)
        x, residuals, rank, s = np.linalg.lstsq(A, B, rcond=None)

        um_eqs, num_vars = A.shape

        # -----------------------------
        # PuLP integer feasibility model
        # -----------------------------
        prob = pulp.LpProblem("IntegerMatrixSolve", pulp.LpStatusOptimal)

        # Integer variables (change lowBound=0 if non-negative required)
        x = [
            pulp.LpVariable(f"x{i}", lowBound=0, cat="Integer")
            for i in range(num_vars)
        ]

        # Add constraints: A x = B
        for i in range(um_eqs):
            prob += (
                pulp.lpSum(A[i, j] * x[j] for j in range(num_vars)) == B[i],
                f"eq_{i}"
            )

        # Dummy objective (we only care about feasibility)
        prob += pulp.lpSum(x)

        # Solve
        status = prob.solve(pulp.PULP_CBC_CMD(msg=False))

        if pulp.LpStatus[status] != "Optimal":
            raise ValueError("No integer solution exists")

        # Extract solution
        solution = np.array([v.value() for v in x], dtype=int)

        machines_fewest_presses += sum(solution)
        # print("Integer solution:", solution)

        # Optional verification
        # print("A @ x =", A @ solution)
        # print("B     =", B)


       
    
    print(machines_fewest_presses)
    # print(sum(machines_fewest_presses)) 


part_2()

        



        




