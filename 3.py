data = [[]]

with open("./data/input_3.txt", "r") as file:
    data = [list(line.strip()) for line in file]

# part 1
def CheckForSquare(x, y):
    new_squares = 0

    # find out the size of the square (horizonally)
    size = 0
    for i, point in enumerate(data[y][x:]):
        if(point == "#" and i > 0):
            size = i

            # find out if a square exists (vertical)
            if(y+size >= len(data[y])): # check if forest is big enough
                break
            
            if(data[y+size][x] == "#" and data[y+size][x+size] == "#"):
                new_squares += 1
            else:
                continue
    return new_squares

def FindSquares(data):
    squares = 0
    for row, y in enumerate(data): # go through each row
        for col, x in enumerate(y): # go throuch each value in a row
            if(x == "#"):
                squares += CheckForSquare(col, row)
    print(f"Total squares: {squares}")

FindSquares(data)

# part 2
def CheckForRotatedSquares(x, y):
    new_squares = 0
    # check for rotated squares (size - 1 times)
    for size in range(len(data[y])-x):
        for i in range(size-1):
            if(y+size >= len(data[y])):
                break
            # check out if trees exist
            if(data[y][x+(i+1)] == "#" and data[y+(i+1)][x+size] == "#" and data[y+size-(i+1)][x] == "#" and data[y+size][x+size-(i+1)] == "#"):
                new_squares += 1
    return new_squares

def CheckForAllSquares(x, y):
    new_squares = 0

    # check for regular squares
    # find out the size of the square (horizonally)
    size = 0
    for i, point in enumerate(data[y][x:]):
        if(point == "#" and i > 0):
            size = i

            # find out if a square exists (vertical)
            if(y+size >= len(data[y])): # check if forest is big enough
                break
            
            if(data[y+size][x] == "#" and data[y+size][x+size] == "#"):
                new_squares += 1
            else:
                continue
    return new_squares

def FindAllSquares(data):
    squares = 0
    for row, y in enumerate(data): # go through each row
        for col, x in enumerate(y): # go throuch each value in a row
            if(x == "#"):
                squares += CheckForAllSquares(col, row)
            squares += CheckForRotatedSquares(col, row)
    print(f"Total squares including rotated: {squares}")

FindAllSquares(data)