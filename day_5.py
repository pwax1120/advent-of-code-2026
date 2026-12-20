import math
from functools import partial

#functions

def keyPress(key, displayString):
    if displayString == "0":
        return key
    return displayString + key

def multiply(key, displayString):
    return str(int(displayString) * int(key))


def divide(key, displayString):
    return str(math.floor(int(displayString) / int(key)))

def replace(keyOut, keyIn, displayString):
    return displayString.replace(keyOut, keyIn)

def octal(displayString):
    return str(format(int(displayString), "o"))

def backspace(displayString):
    if len(displayString) == 1:
        return "0"
    else:
        return displayString[:-1]

# partial() locks in the question-specific key values now; dfs supplies displayString later.
# Keys are strings because the functions concatenate / str.replace with them.
validMoves = [
    partial(keyPress, key="5"),
    partial(multiply, key="6"),
    partial(replace, keyOut="1", keyIn="9"),
    partial(divide, key="3"),
    partial(keyPress, key="3"),
    partial(multiply, key="7"),
    partial(replace, keyOut="0", keyIn="9"),
    octal,
    backspace,
]
numbers = []
def dfs(displayString, depth):
    print(f"{displayString}, {depth}")
    if depth == 3:
        numbers.append(int(displayString))
        return
    else:
        for functions in validMoves:
            dfs(functions(displayString=displayString), depth + 1)

dfs("0", 0) 
print(set(numbers))
print(sum(set(numbers)))



    
