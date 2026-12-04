from itertools import product

def testIfInputCorret(code,testInput):
    for ii in range(len(code)):
        if code[ii] == '?':
            continue
        elif code[ii] == testInput[ii]:
            continue
        else:
            return False
    return True

###############################################################################################################################################################

# hyi miten ruma ratkaisu

def part1(input,colors):

    ans = 0
    for code in input:
        flag = False
        codeLength = len(code)
        for instructionLength in range(1,codeLength+1):
            instructions = product(colors, repeat = instructionLength)
            for instruction in instructions:
                testInput = ((instruction * (codeLength//instructionLength + 1))[:codeLength])
                if testIfInputCorret(code,testInput) == True:
                    ans += instructionLength
                    flag = True
                if flag == True:
                    break
            if flag == True:
                break

    print(ans)

############################################################################################################################################################### 

if __name__ == "__main__":
    with open('input.txt', 'r') as file:
        input = [line.removesuffix("\n") for line in file]

    colors = ['r','o','y','g','b','v']

    part1(input,colors)