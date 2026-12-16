from collections import deque
#converts the text parsing into a graph

#input format: 1663-1015,1264,1018

def textProcess(fileName):
     with open(fileName, "r", encoding="utf-8") as file:

        #starts the graph
        graph = {}

        #iterates through each line
        for line in file:
            vertex = ""
            edges = []
            cleanLine = line.strip()

            #tracks if looking for the vertex, and stores currentEdge
            vertexSearch = True
            currentEdge = ""

        
            for ch in cleanLine:

                #end the search for the vertex
                if ch == "-":
                    vertexSearch = False

                #if we are looking for the vertex still then keep adding ch to it
                elif vertexSearch:
                    vertex += ch

                #if we are at "," then you add the edge to the edges and reset currentEdge
                elif ch == ",":
                    edges.append(currentEdge)
                    currentEdge = ""
                
                #if on a stray character then add it to currentEdge
                else:
                    currentEdge += ch

            #add the end edge
            edges.append(currentEdge)

            #add the vertex into the graph
            if vertex not in graph:
                graph[vertex] = edges
            else:
                graph[vertex] += edges
        
            #add each edge to the graph, or adding the vertex to it
            for edge in edges:
                if edge not in graph:
                    graph[edge] = [vertex]
                else:
                    graph[edge].append(vertex)

        
        return graph

def bfs(graph, node):
    visited = set()
    queue = deque([])
    curLen = 0
    furthestLen = 0
    queue.append((node,0))

    while len(queue) != 0:
        curNode = queue.popleft()
        curLen = curNode[1]
        visited.add(curNode[0])
        
        for edge in graph[curNode[0]]:
            
            if edge not in visited:
                queue.append((edge, curLen + 1))
                visited.add((edge))
        
        furthestLen = max(curLen, furthestLen)

    return furthestLen

def runSimulation(graph):
    ecc = {v: bfs(graph, v) for v in graph}
    diameter = max(ecc.values())
    radius = min(ecc.values())
    middle = [v for v in ecc if ecc[v] == radius]
    return diameter, radius, middle

def manhattanDistance(A,B, graph):
    visited = set()
    queue = deque([])
    curLen = 0
    queue.append((A,0))
    minLen = float("inf")

    while len(queue) != 0:
        curNode = queue.popleft()
        curLen = curNode[1]
        visited.add(curNode[0])
        
        if curNode[0] == B:

            return curLen
        for edge in graph[curNode[0]]:
            
            if edge not in visited:
                queue.append((edge, curLen + 1))
                visited.add((edge))
        
        

    return curLen

def manhattanPoints(distance, coordinate):
    reachableSet = set()
    for x in range(coordinate[0] - distance, coordinate[0] + distance):
        for y in range(coordinate[1] - distance, coordinate[1] + distance):
            if distance == abs(coordinate[0] - x) + abs(coordinate[1] - y):
                reachableSet.add((x,y))
    
    return reachableSet
                
    
graph = textProcess("inputs/day_6_input.txt")
manhattanDistances = { manhattanDistance("1", "2026", graph) : (47,30), manhattanDistance("2", "2026", graph) : (29,59), manhattanDistance("3", "2026", graph):(56,35)}
for n, v in graph.items():
    if len(v) == 2:
        print(n)

#1491, 1499, 51, 1280

a = manhattanPoints(37, (47,30))
b = manhattanPoints(10, (29,59))
c = manhattanPoints(41, (56,35))

distanceOne = manhattanDistance("1", "1491", graph)
distanceTwo = manhattanDistance("1", "1499", graph)
distanceThree = manhattanDistance("1", "51", graph)
distanceFour = manhattanDistance("1", "1280", graph)

print([distanceOne, distanceTwo, distanceThree, distanceFour])
print(a & b & c)
print(len(graph))
print(runSimulation(graph))
