def parse_input(file_path):
    with open(file_path, "r") as file:
        program = file.readline().strip()

    return program

def execute_program(program):

    frequency = {}

    for char in program:
        if char in frequency:
            frequency[char] += 1
        else:
            frequency[char] = 1

    r = 6 * frequency['r']
    v = (6 * (frequency['v'] - 1)) + 5
    b = (6 * (frequency['b'] - 1)) + 5
    g = (6 * (frequency['g'] - 1)) + 5
    o = (6 * (frequency['o'] - 1)) + 4

    return r + v + b + g + o

def main():
    program = parse_input("Day-2/input.txt")
    print(execute_program(program))

if __name__ == "__main__":
    main()