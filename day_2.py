#State values that assign indexes for the standard "roygbv" pattern
states = {"r" : 0, "o" : 1, "y" : 2, "g" : 3, "b" : 4, "v" : 5}

#Simulate function that executes the logic from Part 1's approach
def simulate(input):
    curState = "r"
    distance = 0
    for step in input:
        if step == curState:
            distance += 6
            continue
        
        if states[step] < states[curState]:
            distance += 6 - states[curState]
            curState = "r"
        
        distance += states[step] - states[curState]
        curState = step

    return distance

#Turns the input string into list of waypoints
def textParse(fileName):
    with open(fileName, "r", encoding="utf-8") as file:
        inputList = []
        for line in file:
            cleanLine = line.strip()
            for ch in cleanLine:
                inputList.append(ch)

        return inputList

#Returns the count of each character in the input
def getCount(input):
    counterDict = {}
    for val in input:
        if val in counterDict:
            counterDict[val] += 1
        else:
            counterDict[val] = 1
    
    return counterDict

#Implements the logic described in Part 2 Approach
def setupCustomList(inputDictionary):
    characterOrder = ["r","v","b","g","y","o"]
    customList = []
    for char in characterOrder:
        if char in inputDictionary:
            for i in range(inputDictionary[char]):
                customList.append(char)

    return customList


#To Solve:

#creates the list from input
list = textParse("inputs/day_2_input.txt")

#This runs the simulation for part 1 and prints it
print(f"Part 1 solution: {simulate(list)}")

#Setup and execution for part 2
count = getCount(list)
customList = setupCustomList(count)
print(f"Part 2 solution: {simulate(customList)}")


