import math

#functions
def fiveKey(displayString):
    if displayString == "0":
        return "5"
    return displayString + "5"

def threeKey(displayString):
    if displayString == "0":
        return "3"
    return displayString + "3"

def multiSix(displayString):
    return str(int(displayString) * 6)

def multiSeven(displayString):
    return str(int(displayString) * 6)

def divideThree(displayString):
    return str(math.floor(int(displayString) / 3))

def replaceOneNine(displayString):
    return displayString.replace("1", "9")

def replaceZeroNine(displayString):
    return displayString.replace("0", "9")

def octal(displayString):
    return str(format(int(displayString), "o"))

def backspace(displayString):
    if len(displayString) == 1:
        return "0"
    else:
        return displayString[:-1]

validMoves = [fiveKey, threeKey, multiSix, multiSeven, divideThree, replaceOneNine, replaceZeroNine, octal, backspace]
numbers = []
def dfs(displayString, depth):
    print(f"{displayString}, {depth}")
    if depth == 3:
        numbers.append(int(displayString))
        return
    else:
        for functions in validMoves:
            dfs(functions(displayString), depth + 1)

dfs("0", 0) 
#print(numbers)
#print(set(numbers))
#print(sum(set(numbers)))



    
