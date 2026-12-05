import numpy as np

data = np.loadtxt("./data/input_2.txt", dtype=str, ndmin=1)

pattern = "roygbv"

def RobotProgram(data):
    total_dist = 0
    current_dist = 0
    i = 0
    last_char = pattern[0]

    for instruction in data:
        # add 6 and skip to next if last == current
        if(last_char == instruction):
            total_dist += 6
            last_char = instruction
            continue

        while(instruction != pattern[i]):
            if(i >= 5):
                i = 0
            else:
                i += 1
            current_dist += 1
        total_dist += current_dist
        current_dist = 0
        last_char = instruction

    print(f"Total distance: {total_dist}")

def GetNewTarget(current):
    current_i = pattern.find(current)
    if(current_i == 0):
        return pattern[5]
    else:
        return pattern[current_i - 1]

def Rearrange(data):
    data = list(data)
    new_data = ""
    target = pattern[0]

    for i in range(len(pattern)):
        for char in data:
            if(char == target):
                new_data += char
        target = GetNewTarget(target)
            
    return new_data

#part 1
RobotProgram(data[0])

#part 2
rearranged = Rearrange(data[0])
RobotProgram(rearranged)