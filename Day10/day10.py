from pathlib import Path


def part1(input):
    
    for map in input:

        # Initalize an adjacency matrix
        adjacencyMatrix = []
        INF = int(1e8)
        for ii in range(len(map)):
            adjacencyMatrix.append([INF] * len(map))
            adjacencyMatrix[ii][ii] = 0

        for row in map:
            for 


#############################################################################################################################################################

if __name__ == "__main__":
    with open(Path(__file__).parent / 'test.txt', 'r') as file:
        input = []
        map = []
        for line in file:
            if line == '\n':
                input.append(map)
                map = []
            else:
                map.append(line.removesuffix("\n"))
        input.append(map)

part1(input)