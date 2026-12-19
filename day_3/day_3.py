
def count_squares(grid):

    # Collect coordinates of all trees
    trees = set()

    for r, row in enumerate(grid):
        for c, char in enumerate(row):
            if char == '#':
                trees.add((r, c))

    trees = list(trees)
    tree_set = set(trees)

    count = 0

    # Iterate over every possible pair of trees
    for i in range(len(trees)):
        x1, y1 = trees[i]

        for j in range(i + 1, len(trees)):
            x2, y2 = trees[j]

            # Vector between the two trees
            dx = x2 - x1
            dy = y2 - y1

            # Both possible 90-degree rotations
            rotations = [
                (-dy, dx),
                (dy, -dx)
            ]

            for wx, wy in rotations:

                # Calculate the remaining two corners
                x3 = x2 + wx
                y3 = y2 + wy

                x4 = x1 + wx
                y4 = y1 + wy

                # Check whether both positions contain trees
                if ((x3, y3) in tree_set and
                    (x4, y4) in tree_set):

                    count += 1

    # Every square has four sides and is therefore
    # detected four times
    return count // 4


# Read input file
with open("in_3_part_1.txt", "r") as file:
    grid = [line.strip() for line in file if line.strip()]

# Calculate result
result = count_squares(grid)

print(f"Number of squares: {result}")
