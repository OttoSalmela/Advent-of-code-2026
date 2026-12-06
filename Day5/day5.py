import re
import math
from itertools import product

def append(current,input):
    if current == '0':
        return input
    else:
        return current + input

def multiply(current,input):
    return str(int(current) * int(input))

def divide(current,input):
    return str(math.floor(int(current) / int(input)))

# from geeksforgeeks.org
def octalize(current):
    
    # initializations
    deciNum = int(current)
    octalNum = 0
    countval = 1
    dNo = deciNum

    while (deciNum != 0):

        # decimals remainder is calculated
        remainder = deciNum % 8

        # storing the octalvalue
        octalNum += remainder * countval

        # storing exponential value
        countval = countval * 10
        deciNum //= 8

    return str(octalNum)

def remove(current):
    if len(current) == 1:
        return '0'
    else:
        return current[:-1]

def replace(current,values):
    return current.replace(values[0],values[1])

#############################################################################################################################################################

def part1(input):

    ans = 0
    seenValues = []
    for ii in range(4):
        instructions = product(input, repeat = ii)
        for instruction in instructions:
            current = '0'
            for button in instruction:
                if '*' in button:
                    value = str(re.findall(r'\d+', button)[0])
                    current = multiply(current,value)
                elif '/' in button:
                    value = str(re.findall(r'\d+', button)[0])
                    current = divide(current,value)
                elif '->' in button:
                    values = re.findall(r'\d+', button)
                    current = replace(current,values)
                elif 'oct' in button:
                    current = octalize(current)
                elif 'bksp' in button:
                    current = remove(current)
                else:
                    value = str(re.findall(r'\d+', button)[0])
                    current = append(current,value)

            if current in seenValues:
                continue
            else:
                seenValues.append(current)
                ans += int(current)

    print(ans)

#############################################################################################################################################################

if __name__ == "__main__":
    with open('input.txt', 'r') as file:
        input = file.read().split()

    part1(input)