class Tile:
    def __init__(self, current, possible):
        self.current = current
        self.possible = possible

def removeUnfittingFromAdjacentTiles(ansBoard,row,column):
        
    # categorizing tiles
    toRight = ['-','F','L']
    toLeft = ['-','7','J']
    toDown = ['|','F','7']
    toUp = ['|','L','J']
    noRight = ['|','7','J','#']
    noLeft = ['F','L','|','#']
    noDown = ['-','L','J','#']
    noUp = ['-','F','7','#']

     # list of unfitting tiles in each direction left, up, right, down
    if ansBoard[row][column].current == '#':
        unfitting = [toRight,toDown,toLeft,toUp]
    elif ansBoard[row][column].current == '-':
        unfitting = [noRight,toDown,noLeft,toUp]
    elif ansBoard[row][column].current == '|':
        unfitting = [toRight,noDown,toLeft,noUp]
    elif ansBoard[row][column].current == 'F':
        unfitting = [toRight,toDown,noLeft,noUp]
    elif ansBoard[row][column].current == '7':
        unfitting = [noRight,toDown,toLeft,noUp]
    elif ansBoard[row][column].current == 'L':
        unfitting = [toRight,noDown,noLeft,toUp]
    elif ansBoard[row][column].current == 'J':
        unfitting = [noRight,noDown,toLeft,toUp]

    # go through each adjacent tile and remove unfitting tiles from possibles
    cardinals = [[row, column-1],[row-1, column],[row, column+1],[row+1, column]]
    for ii in range(4):
        try:
            currentTile = ansBoard[cardinals[ii][0]][cardinals[ii][1]]
            for char in unfitting[ii]:
                if char in currentTile.possible:
                    currentTile.possible.remove(char)
            # if only one possible option for tile, make that tiles current value
            if len(currentTile.possible) == 1 and currentTile.current == '.':
                currentTile.current = currentTile.possible[0]
                # check all adjacent tiles after changing
                ansBoard = removeUnfittingFromAdjacentTiles(ansBoard,cardinals[ii][0],cardinals[ii][1])
        except:
            continue

    return ansBoard

def calcPrintTime(ansBoard):
    printTimes = [['|',2],['-',3],['F',5],['7',7],['L',11],['J',13]]
    ans = 0
    for ii in range(0,len(ansBoard)):
        for jj in range(0,len(ansBoard[ii])):
            for kk in range(len(printTimes)):
                if ansBoard[ii][jj].current == printTimes[kk][0]:
                    positionFactor = ii + (jj-1)*1000
                    ans += positionFactor * printTimes[kk][1]
                    continue

    return(ans)
              
#############################################################################################################################################################

def part1(input):


    # create an answer board to store current value and all possible values of each tile

    ansBoard = []
    for ii in range(len(input)):
         ansBoard.append([])
         for jj in range(len(input[ii])):
              ansBoard[ii].append(Tile(input[ii][jj],['-','F','L','|','7','J']))

    # add a border of '#' around the input to help with edges of board
    borderTile = Tile('#',['#'])
    for row in ansBoard:
        row.insert(0,borderTile)
        row.append(borderTile)
    borderRow = [borderTile] * len(ansBoard[0])
    ansBoard.insert(0,borderRow)
    ansBoard.append(borderRow)



    # loop through all tiles
    for ii in range(0,len(ansBoard)):
        for jj in range(0,len(ansBoard[ii])):
            if ansBoard[ii][jj].current == '.':
                continue
            else:
                ansBoard = removeUnfittingFromAdjacentTiles(ansBoard,ii,jj)



    for ii in range(0,len(ansBoard)):
        row = []
        for jj in range(0,len(ansBoard[ii])):
            row.append(ansBoard[ii][jj].current)
        print(row)

    print(calcPrintTime(ansBoard))
              


#############################################################################################################################################################

if __name__ == "__main__":
    with open('input.txt', 'r') as file:
        input = [line.removesuffix("\n") for line in file]

    part1(input)