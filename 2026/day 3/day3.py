# 2026 AoC day 3 part 1

import sys
from collections import Counter
from pathlib import Path

input_path = Path(__file__).resolve().parent / "input.txt"

with input_path.open(encoding="utf-8") as file:
    grid = [line.strip() for line in file if line.strip()]

height = len(grid)
width = len(grid[0])

print(height, width)

# replace with less complex version
# def is_square(grid, top, left, side):
#     bottom = top + side
#     right = left + side

#     if grid[top][left] is "#":
#         grid_top_left_is_hash = True
#     elif grid[top][left] is ".":
#         grid_top_left_is_hash = False

#     if grid[top][right] is "#":
#         grid_top_right_is_hash = True
#     elif grid[top][right] is ".":
#         grid_top_right_is_hash = False

#     if grid[bottom][right] is "#":
#         grid_bottom_right_is_hash = True
#     elif grid[bottom][right] is ".":
#         grid_bottom_right_is_hash = False

#     if grid[bottom][left] is "#":
#         grid_bottom_left_is_hash = True
#     elif grid[bottom][left] is ".":
#         grid_bottom_left_is_hash = False

#     if grid_top_right_is_hash is True and grid_bottom_left_is_hash is True and grid_bottom_right_is_hash is True and grid_top_left_is_hash is True:
#         return True
#     elif grid_top_left_is_hash or grid_bottom_right_is_hash or grid_bottom_left_is_hash or grid_top_right_is_hash is False:
#         return False

def is_square(grid, top, left, side):
    bottom = top + side
    right = left + side

    return (
        grid[top][left] == "#"
        and grid[top][right] == "#"
        and grid[bottom][left] == "#"
        and grid[bottom][right] == "#"
    )

# test of function is_square
# sample = [
#     "##..#",
#     "##...",
#     ".....",
#     ".....",
#     "#...#",
# ]

# print(f"should be true = {is_square(sample, 0, 0, 4)}")  # should be true
# print(f"should be false = {is_square(sample, 0, 0, 3)}")  # should be false
# print(f"should be true = {is_square(sample, 0, 0, 1)}") # should be true

# print(f"should be true = {is_square_new(sample, 0, 0, 4)}")  # should be true
# print(f"should be false = {is_square_new(sample, 0, 0, 3)}")  # should be false
# print(f"should be true = {is_square_new(sample, 0, 0, 1)}") # should be true

# sample = [
#     "#####",
#     "#####",
#     "#####",
#     "#####",
#     "#####",
# ]

# height = len(sample)
# width = len(sample[0])
# grid = sample

square_count = 0

for top in range(height):
    for left in range(width):
        max_side = min(height - top, width - left) - 1

        for side in range(1, max_side + 1):
            if is_square(grid, top, left, side):
                square_count += 1

print(f"square_count = {square_count}")

