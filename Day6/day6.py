def addEdge(matrix, i, j):
    matrix[i][j] = 1
    matrix[j][i] = 1

def displayMatrix(matrix):
    for row in matrix:
        print(" ".join(map(str, row)))

# Copied form https://www.geeksforgeeks.org/dsa/floyd-warshall-algorithm-in-python/
# Solves the all-pairs shortest path
# problem using Floyd Warshall algorithm
def floydWarshall(graph):
    V = len(graph)

    # Add all vertices one by one to
    # the set of intermediate vertices.
    for k in range(V):

        # Pick all vertices as source one by one
        for i in range(V):

            # Pick all vertices as destination
            # for the above picked source
            for j in range(V):

                # If vertex k is on the shortest path from
                # i to j, then update the value of graph[i][j]

                if (graph[i][j] > (graph[i][k] + graph[k][j])):
                    graph[i][j] = graph[i][k] + graph[k][j]


#############################################################################################################################################################

def part1(input):

    # Create a list of light IDs
    lightIDs = []
    for line in input:
        light = line[0]
        connectedLigths = line[1].split(',')
        if int(light) not in lightIDs:
            lightIDs.append(int(light))
        for light in connectedLigths:
            if int(light) not in lightIDs:
                lightIDs.append(int(light))

    # Initalize an adjacency matrix
    numberOfLights = len(lightIDs)
    adjacencyMatrix = []
    INF = int(1e8)
    for ii in range(numberOfLights):
        adjacencyMatrix.append([INF] * numberOfLights)
        adjacencyMatrix[ii][ii] = 0

    # Add edges from input to adjacency matrix
    for line in input:
        light = line[0]
        connectedLigths = line[1].split(',')
        for connectedLight in connectedLigths:
            addEdge(adjacencyMatrix, lightIDs.index(int(light)), lightIDs.index(int(connectedLight)))

    # Fill shortest paths between all nodes using Floyd-Warshall algorithm
    floydWarshall(adjacencyMatrix)

    # The light with the smallest eccentricity (distance to furthest node) is the center
    eccentricities = []
    for row in adjacencyMatrix:
        eccentricities.append(max(row))

    minEccentricityPos = eccentricities.index(min(eccentricities))
    print(lightIDs[minEccentricityPos])
        


#############################################################################################################################################################

if __name__ == "__main__":

    input = []
    with open('input.txt', 'r') as file:
        for line in file:
            line = line.removesuffix("\n")
            line = line.split('-')
            input.append(line)

    part1(input)
