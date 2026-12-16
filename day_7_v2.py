import re
def textParse(fileName):
    with open(fileName, "r", encoding="utf-8") as file:
        L, D, B, fullset = {}, {}, {}, set()
        for line in file:
            cleanLine = line.strip()
            segments = cleanLine.split(" ")
        
            if "at" in cleanLine:
                numbers = [int(n) for n in re.findall(r"\d+", cleanLine)]
                L[segments[0]] = (numbers[0], numbers[1])
                fullset.add(segments[0])
            elif "from" in cleanLine:
                numbers = segments[2].split(",")
                if segments[0] in D:
                    D[segments[0]][segments[-1]] = (int(numbers[0]), int(numbers[1]))
                else:
                    D[segments[0]] = {segments[-1] : (int(numbers[0]), int(numbers[1]))}
                if segments[-1] in D:
                    D[segments[-1]][segments[0]] = (-int(numbers[0]), -int(numbers[1]))
                else:
                    D[segments[-1]] = {segments[0] : (-int(numbers[0]), -int(numbers[1]))}
                fullset.add(segments[-1])
                fullset.add(segments[0])
            elif "between" in  cleanLine:
                if segments[0] in B:
                    B[segments[0]].append([segments[-3], segments[-1]])
                else:
                    B[segments[0]] = [[segments[-3], segments[-1]]]
                
                fullset.add(segments[0])
                fullset.add(segments[-3])
                fullset.add(segments[-1])
    
    return L, D, B, fullset

def extractD(L,D):
    for key, value in D.items():
        for ID, coord in value.items():
            if ID in L:
                L[key] = (L[ID][0] + coord[0], L[ID][1] + coord[1])

    return L

def extractB(L,B):
    for key, value in B.items():
        for pairs in value:
            if pairs[0] in L and pairs[1] in L:
                locationOne = L[pairs[0]]
                locationTwo = L[pairs[1]]
                L[key] = ((locationOne[0] + locationTwo[0]) / 2, (locationOne[1] + locationTwo[1]) / 2)
            elif key in L and pairs[0] in L:
                locationOne = L[pairs[0]]
                locationTwo = L[key]
                L[pairs[1]] = (2 * locationTwo[0] - locationOne[0], 2 * locationTwo[1] - locationTwo[1])
            elif key in L and pairs[1] in L:
                locationOne = L[pairs[1]]
                locationTwo = L[key]
                L[pairs[0]] = (2 * locationTwo[0] - locationOne[0], 2 * locationTwo[1] - locationTwo[1])
    return L

if __name__ == "__main__":
    L, D, B, fullset = textParse("inputs/day_7_input_test.txt")
    print(len(fullset))
    goal = "X"
    curL = 0
    while len(L) > curL:
        curL = len(L)
        L = extractB(L,B)
        L = extractD(L,D)
    
    print(len(L))
    #print(L)
    
    
    