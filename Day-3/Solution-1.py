def parse_input(file_path):
    with open(file_path, "r") as file:
        map = file.readlines()
    return map

def find_tree_square(map):
    tree_squares = 0
    for i in range(len(map)):
        list = []
        line = map[i]
        line = line.strip()
        for j in range(len(line)):
            spot = line[j]
            if spot == "#":
                for k in range(j+1, len(line)):
                    next_spot = line[k]
                    if next_spot == "#":
                        list.append((j, k))
        for pair in list:
            square_length = pair[1] - pair[0]
            side = i + square_length
            if side < len(map):
                if map[side][pair[0]] == "#" and map[side][pair[1]] == "#":
                    tree_squares += 1
    return tree_squares

def main():
    map = parse_input("Day-3/input.txt")
    print(find_tree_square(map))

if __name__ == "__main__":
    main()