# this has 5 typecheck errors, but it solved the puzzle so whatever lol

import sys
from collections import Counter
from pathlib import Path

input_path = Path(__file__).resolve().parent / "day2-input.txt"

print(f"input path = {input_path}")

robot_program = 0

with input_path.open(encoding="utf-8") as file:
    robot_program = file.read().strip()

print(f"robot_program = {robot_program}")

field = "roygbv" * 5000

distance = 0
program_marker = 0

# robot_program = "rybryb"

counts = Counter(robot_program)
repeating_sequence = "roygbv"
current = "r"  # index of the current color; red is 0

# while counts:
#     # find the available color with the greatest forward distance
#     # func 1
#     if counts[current] == 1 and current == "r":
#             # add that distance to `distance`
#             distance += 6
#             print("ran func 1")
#             print(f"current = {current}, counts[current] = {counts[current]}, distance = {distance}")

#     # func 2
#     if current in counts:

#         if counts[current] > 1:
#              if current == "r":
#                  distance += 6 * counts[current]

#         elif counts[current] == 1 and current != "r":
#              distance += 6 * counts[current]

#         del counts[current]
#         print("ran func 2")
#         print(f"current = {current}, counts[current] = {counts[current]}, distance = {distance}")

#     # func 3
#     for char in repeating_sequence:

#         if char in counts:
             
#              current_index = repeating_sequence.index(current)
#              next_index = repeating_sequence.index(char)

#              jump = (next_index - current_index) % len(repeating_sequence)
#              distance += jump
#              counts[char] -= 1
#              current = char
#              break
#         print("ran func 3")
#         print(f"current = {current}, counts[current] = {counts[current]}, distance = {distance}")

#     # func 4    
#     if current in counts and counts[current] == 0:
#         del counts[current]
#         print("ran func 4")
#         print(f"current = {current}, counts[current] = {counts[current]}, distance = {distance}")

# new loop to replace old one

best_color = None
best_distance = -1

while counts:
    best_color = None
    best_distance = -1
    iteration = 0

    for color in repeating_sequence:
         if counts[color] > 0:
              steps = (
                   repeating_sequence.index(color) - repeating_sequence.index(current)
              ) % len(repeating_sequence)

              if steps == 0:
                   steps = len(repeating_sequence)
        
              if steps > best_distance:
                   best_distance = steps
                   best_color = color

    distance += best_distance 
    current = best_color
    counts[best_color] -= 1

    iteration = iteration + 1

    if counts[best_color] == 0:
         del counts[best_color]

    #print(f"counts[best_color] = {counts[best_color]}")
   
    print(f"iteration = {iteration}, best_color = {best_color}, best_distance = {best_distance}, counts[best_color] = {counts[best_color]}")

print(f"distance = {distance}")
