
def textParse(fileName):
    with open(fileName, "r", encoding="utf-8") as file:
        map = []
        for line in file:
            mapLine = []
            cleanLine = line.strip()
            for ch in cleanLine:
                if ch == "#":
                    mapLine.append(1)
                else:
                    mapLine.append(0)

            map.append(mapLine)
        
        return map

def countMap(map):
    x = len(map[0])
    y = len(map)
    count = 0

    for j in range(y):
        for i in range(x):
            if map[j][i]:
                count += checkSquare(i,j, x, y)
    
    return count


def checkSquare(curX,curY,endX, endY):
    count = 0
    if curX < endX and curY < endY:
        checkX = curX + 1
    else:
        return count
    
    while checkX < endX:
        if map[curY][checkX]:
            sideLen = checkX - curX
            if curY + sideLen < endY:
                if map[curY + sideLen][checkX] and map[curY + sideLen][curX]:
                    count += 1
        
        checkX += 1
    
    return count


map = textParse("inputs/day_3_input.txt")
value = countMap(map)
print(value)