from pathlib import Path

def part_one(instructions: str) -> int:
    total_distance = 0 
    current = 0  #current index 

    colours = {
        'r': 0,
        'o': 1,
        'y': 2,
        'g': 3,
        'b': 4,
        'v': 5
    }

    #always start at r
    for instruction in instructions:
        target = colours[instruction]
        distance = (target - current) % 6 

        if distance == 0: # target is current color
            distance = 6 
        total_distance += distance
        current = target 
    return total_distance


def findMax(current: int, instructions: list[str]) -> str:
    colours = {
        'r': 0,
        'o': 1,
        'y': 2,
        'g': 3,
        'b': 4,
        'v': 5
    }

    current_max = 0
    best = ""

    for instruction in instructions:
        target = colours[instruction]
        distance = (target - current) % 6

        if distance == 0:
            distance = 6

        if distance > current_max:
            current_max = distance
            best = instruction

        if current_max == 6:
            break

    return best
        

def part_two(instructions: str) -> int:
    colours = {
        'r': 0,
        'o': 1,
        'y': 2,
        'g': 3,
        'b': 4,
        'v': 5
    }

    current = 0
    rearranged = ""
    remaining = list(instructions)

    while remaining:
        best = findMax(current, remaining)
        remaining.remove(best)
        rearranged += best
        current = colours[best]

    return part_one(rearranged)

#perhaps a counter approach might have been better
"""
from collections import Counter
def part_two(instructions:str) -> int:
    colors = "roygbv
    frequency = Counter(instructions): # {r:6, y:2 } etc

    current, total_distance = 0, 0
    for _ in range(len(instructions)):
        for distance in range(6,0,-1):
            target = (current+distance)%6
            colour = colors[target]

            if remaining[colour] > 0:
                remaining[colour] -= 1
                total_distance += distance


"""
if __name__ == "__main__":
    input_path = Path(__file__).with_name("input.txt")

    instructions = input_path.read_text().strip()

    print("Part One:", part_one(instructions))
    print("Part Two:", part_two(instructions))
