import heapq


#Takes the list of input values, and converts them into a maxheap
def countFrequencies(inputList):
    counter = {}

    for input in inputList:
        if input in counter:
            counter[input] -= 1
        else:
            counter[input] = - 1

    return counter

def nLargest(n, input):

    nLargestValues = heapq.nsmallest(n, input, key=input.get)

    return nLargestValues

def nSmallest(n, input):

    nSmallestValues = heapq.nlargest(n, input, key=input.get)

    return nSmallestValues

def parseInput(fileName):
    with open(fileName, "r", encoding="utf-8") as file:
        inputList = []
        for line in file:
            cleanLine = line.strip()
            lineValue = ""
            for ch in cleanLine:
                lineValue += ch

            inputList.append(int(lineValue))

    return inputList

def listProduct(inputListForProduct):
    product = 1
    for num in inputListForProduct:
        product *= num
    
    return product

#main script part 1
inputList = parseInput("dec_1/12_1_p1_input.txt")
counter = countFrequencies(inputList)
threeLargestValues = nLargest(3, counter)
answerPartOne = listProduct(threeLargestValues)
print(answerPartOne)

#main script part 2
threeSmallestValues = nSmallest(3, counter)
answerPartTwo = listProduct(threeSmallestValues)
print(answerPartTwo)
