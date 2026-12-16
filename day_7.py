import re
# set the concrete locations as base cases in the tree, then if you're halfway between then your children are both 
class Node: 
    def __init__(self, name, tuple):
        self.name = name
        self.tuple = tuple
        self.left = None
        self.right = None
    def __str__(self):
        return f"Node : {self.name}, Value: {self.tuple}, Child 1: {self.left}, Child 2: {self.right}"
    

def textParse(fileName):
    with open(fileName, "r", encoding="utf-8") as file:
        nodeStore = {}
        for line in file:
            cleanLine = line.strip()
            lineNode = Node("", ())
            segments = cleanLine.split(" ")
            lineNode.name = segments[0]

            if "at" in cleanLine:
                numbers = [int(n) for n in re.findall(r"\d+", cleanLine)]
                lineNode.tuple = (numbers[0], numbers[1])
            elif "from" in cleanLine:
                lineNode.left = segments[-1]
                numbers = segments[2].split(",")
                lineNode.tuple = (int(numbers[0]), int(numbers[1]))
                
            elif "between" in  cleanLine:
                lineNode.left = segments[-3]
                lineNode.right = segments[-1]
            
        
            nodeStore[lineNode.name] = lineNode
        

    return nodeStore

def evaluateTree(node):
    if node.left == None:
        return node
    
    if node.right == None:
        lowerValue = evaluateTree(node.left).tuple
        node.tuple = (node.tuple[0] + lowerValue[0], node.tuple[1] + lowerValue[1])
        return node
    
    #between calculation
    leftVal = evaluateTree(node.left)
    rightVal = evaluateTree(node.right)
    node.tuple = ((leftVal.tuple[0] + rightVal.tuple[0]) / 2, (leftVal.tuple[1] + rightVal.tuple[1]) / 2)
    return node


if __name__ == "__main__":
    nodes = textParse("inputs/day_7_input.txt")
    
    for name, object in nodes.items():
        if object.left != None and object.left in nodes:
            object.left = nodes[object.left]
        if object.right != None and object.right in nodes:
            object.right = nodes[object.right]
        
    shovelValue = evaluateTree(nodes["SHOVEL"]).tuple
    print(shovelValue)
    xValue = evaluateTree(nodes["GDSFSD"]).tuple
    print(xValue)
            


