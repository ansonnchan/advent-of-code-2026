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


    
if __name__ == "__main__":
    input_path = Path(__file__).with_name("input.txt")
    grid = input_path.read_text().splitlines()
    print("Part One:", part_one(grid))
