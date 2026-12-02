def parse_input(file_path):
    with open(file_path, "r") as file:
        program = file.readline().strip()

    return program

def execute_program(program):

    keys = {'r': 0, 'o' : 1, 'y': 2, 'g' : 3, 'b' : 4, 'v' : 5}

    distance = keys[program[0]] - keys['r']

    for i in range(len(program)):

        char = program[i]
        next_char = program[i + 1] if i + 1 < len(program) else None

        if next_char is None:
            print("Finished processing the program.")
            break
        
        if char in keys:
            if char == next_char:
                distance += 6
            if keys[char] < keys[next_char]:
                distance += (keys[next_char] - keys[char])
            if keys[char] > keys[next_char]:
                distance += (6 - (keys[char] - keys[next_char]))
        else:
            print("Invalid character:", char)

        i += 1

    return distance

def main():
    program = parse_input("Day-2/input.txt")
    print(execute_program(program))

if __name__ == "__main__":
    main()