def part1(input):


    ans = 0

    maxSquareLen = len(input)
    # Iterate through all square sizes
    for squareLen in range(2,maxSquareLen+1):
        # Iterate from top to bottom of input matrix
        for ii in range(0,maxSquareLen-squareLen+1):
            # Iterate from left to right of input matrix
            for jj in range(0,maxSquareLen-squareLen+1):
                # Check if all conrers are #
                if input[ii][jj] == '#' and input[ii][jj+squareLen-1] == '#' and input[ii+squareLen-1][jj] == '#' and input[ii+squareLen-1][jj+squareLen-1] == '#':
                    ans += 1

    print(ans)

###############################################################################################################################################################

#def part2(input):
    # kahtellaa syssymmällä

###############################################################################################################################################################
if __name__ == "__main__":
    with open('input.txt', 'r') as file:
        input = [list(line.removesuffix("\n")) for line in file]

    part1(input)

    

    