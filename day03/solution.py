from pathlib import Path

"""
trees are '#', ground is "." <- guaranteeded input is either 

"""
def part_one(grid: list[str]) -> int:
    count = 0 
    height, width = len(grid), len(grid[0])

    for row in range(height):
        for col in range(width):
            if grid[row][col] == ".": #really, we can do != "#" to be safer
                continue 

            max_size = min(height-row, width-col) #max size of square

            for size in range(1, max_size):
                if grid[row][col+size] == "#" and grid[row+size][col] == "#" and grid[row+size][col+size] == "#":
                    count +=1 

    return count 


from itertools import combinations

def part_two(grid: list[str]) -> int:
    trees = {
        (row, col)
        for row, line in enumerate(grid)
        for col, cell in enumerate(line)
        if cell == "#"
    }

    count = 0

    # Treat each pair of trees as a possible side.
    for (row_a, col_a), (row_b, col_b) in combinations(trees, 2):
        dr = row_b - row_a
        dc = col_b - col_a

        # The other corners could be on either side.
        for perpendicular_row, perpendicular_col in (
            (-dc, dr),
            (dc, -dr),
        ):
            corner_c = (
                row_a + perpendicular_row,
                col_a + perpendicular_col,
            )
            corner_d = (
                row_b + perpendicular_row,
                col_b + perpendicular_col,
            )

            if corner_c in trees and corner_d in trees:
                count += 1

    # Each square is discovered once from each of its four sides.
    return count // 4


    
if __name__ == "__main__":
    input_path = Path(__file__).with_name("input.txt")
    grid = input_path.read_text().splitlines()
    print("Part One:", part_one(grid))
    print("Part Two:", part_two(grid))
