######################
#
# 1. import the string and then pad the graph with #'s
# 2. handle the logic cases, so you both open spaces and required ones
# Required spaces should be either 0, 1, or 2 - 0: check opens looking for 2 open to bind, 1: check opens but looking for 1 open to bind, 2: you have your key and it's updated
# Open spaces: returns the number of open and their positions (N: 0, E, 1, S: 2, W: 3)

def textParse(fileName):
    with open(fileName, "r", encoding="utf-8") as file:
        # Map each character into a 2D array, dropping the newline characters
        grid = [list(line.rstrip("\n")) for line in file]

    width = len(grid[0])

    # Pad each row with a '#' on the left and right
    padded = [["#"] + row + ["#"] for row in grid]

    # Add a full row of '#' on the top and bottom
    border = ["#"] * (width + 2)
    padded.insert(0, border)
    padded.append(list(border))

    return padded


def openSpaces(x, y, grid):
    # Neighbor offsets in direction order: North: 0, East: 1, South: 2, West: 3
    offsets = [(-1, 0), (0, 1), (1, 0), (0, -1)]

    # Collect each direction whose neighbor is an open space '.'
    return tuple(direction for direction, (dx, dy) in enumerate(offsets)
                 if grid[x + dx][y + dy] == ".")


def requiredConnections(x, y, grid):
    # Neighbor offsets and the characters that count for each direction
    # North: 0, East: 1, South: 2, West: 3
    checks = [
        ((-1, 0), "|F7"),  # North
        ((0, 1), "-7J"),   # East
        ((1, 0), "|LJ"),   # South
        ((0, -1), "-FL"),  # West
    ]

    # Collect each direction whose neighbor is one of the listed characters
    return tuple(direction for direction, ((dx, dy), chars) in enumerate(checks)
                 if grid[x + dx][y + dy] in chars)


# Pair of directions -> pipe character (North: 0, East: 1, South: 2, West: 3)
PIPE_FOR_DIRECTIONS = {
    (0, 2): "|",
    (1, 3): "-",
    (1, 2): "F",
    (2, 3): "7",
    (0, 1): "L",
    (0, 3): "J",
}


def processIndex(x, y, grid):
    required = requiredConnections(x, y, grid)

    # Exactly two pipes connect here, so the tile is fixed
    if len(required) == 2:
        return PIPE_FOR_DIRECTIONS[required]

    # Zero or one required connection: fill in with open spaces if that makes exactly two
    if len(required) < 2:
        open_ = openSpaces(x, y, grid)
        if len(required) + len(open_) == 2:
            return PIPE_FOR_DIRECTIONS[tuple(sorted(required + open_))]

    return None


def solveBoard(grid):
    updated = True

    # Keep sweeping the board until a full pass changes nothing
    while updated:
        updated = False

        # Skip the '#' padding on the outside
        for x in range(1, len(grid) - 1):
            for y in range(1, len(grid[x]) - 1):
                # Only fill in open spaces
                if grid[x][y] != ".":
                    continue

                result = processIndex(x, y, grid)
                if result is not None:
                    grid[x][y] = result
                    updated = True

    # Strip the '#' padding before returning
    return [row[1:-1] for row in grid[1:-1]]


# Scalar for each pipe character; any other character adds nothing
PIPE_SCALARS = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}


def calculateBoard(grid):
    total = 0
    for row, line in enumerate(grid):
        for col, cell in enumerate(line):
            if cell in PIPE_SCALARS:
                position = col * 1000 + row + 1
                total += position * PIPE_SCALARS[cell]
    return total


if __name__ == "__main__":
    map = textParse("inputs/day_9_input.txt")
    solvedMap = solveBoard(map)
    demo = [["F", "-", "7"], ["|", "#", "|"], ["L", "-", "J"]]
    print(calculateBoard(solvedMap))