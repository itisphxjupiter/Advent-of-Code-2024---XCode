# written by *me* w/ help from copilot on 2026.12.23

from collections import Counter
from pathlib import Path
import math

print("Script started")

input_path = Path("/Users/itsphxjupiter/Projects/Advent of Code/Advent-of-Code-2024---XCode/2026 day 1/input_day1.txt").with_name("input_day1.txt")

with input_path.open(encoding="utf-8") as file:
    numbers = [int(line.strip()) for line in file if line.strip()]

top_three = Counter(numbers).most_common(3)

least_common = sorted(Counter(numbers).items(), key=lambda item: item[1])[:3]

for number, count in top_three:
    print(f"most common > {number}: {count} times")

for number, count in least_common:
    print(f"least common > {number}: {count} times")

product_least = 1
for number, count in least_common:
    product_least *= number 

print(f"prod least: {product_least}")