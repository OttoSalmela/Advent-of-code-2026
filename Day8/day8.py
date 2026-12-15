

def part1(input):
    seed = input[0].split(' ')[1]
    passwordStart = int(input[1].split(' ')[2]) - 1
    passwordLength = int(input[2].split(' ')[2])
    passwordEnd = passwordStart + passwordLength

    string = seed

    N = 0
    while len(string) <= passwordEnd:
        addition = string[N:N+N+1]
        string += addition[::-1]
        N += 1

    password = string[passwordStart:passwordEnd]
    print(password)

#############################################################################################################################################################


if __name__ == "__main__":
    with open('input.txt', 'r') as file:
        input = [line.removesuffix("\n") for line in file]

    part1(input)