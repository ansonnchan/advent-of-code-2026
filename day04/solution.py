from pathlib import Path

"""

"""

from typing import List 

def minimum_instructions(barcode: str) -> int:

    for length in range(1,len(barcode)+1):
        pattern = [None]*length
        valid = True #condition flag 

        for index, color in enumerate(barcode):
            if color == "?":
                continue
            slot = index % length

            if pattern[slot] is None:
                pattern[slot] = color
            elif pattern[slot] != color:
                valid = False
                break

        if valid:
            return length

    return len(barcode)

def part_one(barcodes: list[str]) -> int:
    return sum(minimum_instructions(barcode) for barcode in barcodes)

def part_two(barcode: str) -> int:
    return minimum_instructions(barcode)

if __name__ == "__main__":
    input_path = Path(__file__).with_name("input.txt")
    barcodes = input_path.read_text().splitlines()

    barcode = "".join(barcodes)

    print("Part One:", part_one(barcodes))
    print("Part Two:", part_two(barcode))
