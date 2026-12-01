import math

def part1(input):

    input.sort()
    seen = []
    repetitions = []

    for ii in range(len(input)):
        if input[ii] in seen:
            repetitions[-1] += 1
        else:
            seen.append(input[ii])
            repetitions.append(1)

    topThree = []

    for ii in range(0,3):
        mostRepeatedLocation = repetitions.index(max(repetitions))
        mostRepeated = seen[mostRepeatedLocation]

        topThree.append(mostRepeated)

        seen.pop(mostRepeatedLocation)
        repetitions.pop(mostRepeatedLocation)

    ans = math.prod(topThree)
    print(ans)

#################################################################################################################################################################

def part2(input):

    input.sort()
    seen = []
    repetitions = []

    for ii in range(len(input)):
        if input[ii] in seen:
            repetitions[-1] += 1
        else:
            seen.append(input[ii])
            repetitions.append(1)

    minThree = []

    for ii in range(0,3):
        mostRepeatedLocation = repetitions.index(min(repetitions))
        mostRepeated = seen[mostRepeatedLocation]

        minThree.append(mostRepeated)

        seen.pop(mostRepeatedLocation)
        repetitions.pop(mostRepeatedLocation)

    ans = math.prod(minThree)
    print(ans)

################################################################################################################################################################

if __name__ == "__main__":
    with open('input.txt', 'r') as file:
        input = [int(line.strip()) for line in file]

    part1(input)
    part2(input)