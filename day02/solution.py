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




if __name__ == "__main__":
    input_path = Path(__file__).with_name("input.txt")

    instructions = input_path.read_text().strip()

    print("Part One:", part_one(instructions))
