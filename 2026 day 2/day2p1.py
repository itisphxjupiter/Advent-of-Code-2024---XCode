# solved! :D

import sys
# error mitigated by commenting out this line
# from get_input import fetch_input
from collections import Counter
from pathlib import Path

input_path = Path(__file__).resolve().parent / "day2-input.txt"

print(f"input path = {input_path}")

robot_program = 0

#with input_path.open() as file:
#    for line in file:
#        robot_program = 0
#        robot_program = file.read().strip()


with input_path.open(encoding="utf-8") as file:
    robot_program = file.read().strip()


print(f"robot_program = {robot_program}")

# robot_program = fetch_input(2026, 2)
# temporary for testing
# robot_program = "obbvb"

field = "roygbv" * 5000

distance = 0
program_marker = 0

for instruction in robot_program:
    step = 0

    while True:
        step += 1
        program_marker = (program_marker + 1) % len(field)

        if field[program_marker] == instruction:
            break
    
    distance += step

print(f"distance = {distance}")