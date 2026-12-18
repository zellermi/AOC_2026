
def count_squares(grid):
    rows = len(grid)
    cols = len(grid[0])
    count = 0

    for r in range(rows):
        for c in range(cols):

            if grid[r][c] != '#':
                continue

            # Maximum possible square size from this position
            max_size = min(rows - r, cols - c)

            for d in range(1, max_size):

                if (grid[r][c + d] == '#' and
                    grid[r + d][c] == '#' and
                    grid[r + d][c + d] == '#'):

                    count += 1

    return count


# Read input file
with open("in_3_part_1.txt", "r") as file:
    grid = [line.strip() for line in file if line.strip()]

# Calculate and print result
result = count_squares(grid)

print(f"Number of squares: {result}")




