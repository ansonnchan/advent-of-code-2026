"""Advent of Code 2026 — Day 01 solution."""

# Part One 

"""
So clearly the goal here is to find the top three most frequent

- use a counter 
"""

from collections import Counter
from pathlib import Path 

input_path = Path(__file__).with_name("input.txt") #our input
ids = [int(line) for line in input_path.read_text().splitlines() if line]

counts = Counter(ids)

three_most_common = counts.most_common(3)

print(three_most_common) #gives us [(a,b), (c,d), (e,f)] where a,c,e are the values, and b,d,f are frequencies

answer = 1 
for value, frequency in three_most_common:
    answer *= value

print(answer)