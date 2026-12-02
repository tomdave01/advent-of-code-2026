def parse_input(file_path):
    with open(file_path, "r") as file:
        IDs = [int(line.strip()) for line in file.readlines()]
    return IDs

def sort_IDs(IDs):
    frequency = {}
    for ID in IDs:
        if ID in frequency:
            frequency[ID] += 1
        else:
            frequency[ID] = 1
    sorted_frequency = sorted(frequency.items(), key=lambda item: item[1], reverse=True)
    
    return sorted_frequency


def main():
    file_path = "Day-1/input.txt"
    IDs = parse_input(file_path)

    sorted_IDs = sort_IDs(IDs)

    top_three = sorted_IDs[:3]
    bottom_three = sorted_IDs[-3:]

    product_of_top = top_three[0][0] * top_three[1][0] * top_three[2][0]
    product_of_bottom = bottom_three[0][0] * bottom_three[1][0] * bottom_three[2][0]

    print(product_of_top)
    print(product_of_bottom)



if __name__ == "__main__":
    main()