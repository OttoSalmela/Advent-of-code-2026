def getCoordinates(point, input):
    for line in input:
        if line[0] == point:
            if 'at' in line:
                x = int(line[3].split(',')[0])
                y = int(line[3].split(',')[1])
                return x,y
            elif 'from' in line:
                source = line[4]
                xInstruction = int(line[2].split(',')[0])
                yInstruction = int(line[2].split(',')[1])
                return getCoordinatesFrom(source, xInstruction, yInstruction, input)
            elif 'between' in line:
                source1 = line[3]
                source2 = line[5]
                return getCoordinatesBetween(source1, source2, input)

def getCoordinatesFrom(point, xInstruction, yInstruction, input):
    x,y = getCoordinates(point, input)
    return x+xInstruction, y+yInstruction

def getCoordinatesBetween(point1, point2, input):
    x1,y1 = getCoordinates(point1, input)
    x2,y2 = getCoordinates(point2, input)
    return int((x1+x2)/2), int((y1+y2)/2)


#############################################################################################################################################################

if __name__ == "__main__":
    with open('input.txt', 'r') as file:
        input = [(line.removesuffix("\n")).split(' ') for line in file]

    # part1
    print(getCoordinates('SHOVEL',input))