# written by *me* w/ help from copilot on 2026.12.23

from collections import Counter
from pathlib import Path
import math

print("Script started")

input_path = Path("/Users/itsphxjupiter/Projects/Advent of Code/Advent-of-Code-2024---XCode/2026 day 1/input_day1.txt").with_name("input_day1.txt")

with input_path.open(encoding="utf-8") as file:
    numbers = [int(line.strip()) for line in file if line.strip()]

top_three = Counter(numbers).most_common(3)

for number, count in top_three:
    print(f"{number}: {count} times")

final_answer = 818 * 764 * 203

print(f"{final_answer} is the answer!!!!!!1!!!11!!!1111")
