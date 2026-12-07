def parse_input(file_path):
    with open(file_path, "r") as file:
        map = file.readlines()
    return map

def dist_between_trees(tree1, tree2):
    return (abs(tree2[0] - tree1[0]), abs(tree2[1] - tree1[1]))


def find_all_trees(map):
    trees = []
    for i in range(len(map)):
        line = map[i]
        line = line.strip()
        for j in range(len(line)):
            spot = line[j]
            if spot == "#":
                trees.append((i, j))
    return trees



def find_pairs_of_trees(tree, trees):
    pairs = []
    for other_tree in trees:
        if (tree != other_tree) and (tree[0] != other_tree[0]) and (tree[1] != other_tree[1]) and (other_tree[0] > tree[0]) and (other_tree[1] > tree[1]):
            pairs.append((tree, other_tree))
    return pairs

                    
def find_tree_squares(trees):
    tree_squares = 0
    
    for tree in trees:
        pairs = find_pairs_of_trees(tree, trees)
        for pair in pairs:

            tree1 = pair[0]
            tree2 = pair[1]
            distance = dist_between_trees(tree1, tree2)

            tree3 = ((tree2[0] + distance[1]), (tree2[1] - distance[0]))
            tree4 = ((tree1[0] + distance[1]), (tree1[1] - distance[0]))

            if tree3 in trees:
                if tree4 in trees:
                    tree_squares += 1
            
    return tree_squares

def main():
    map = parse_input("Day-3/input.txt")
    trees = find_all_trees(map) 
    print(find_tree_squares(trees))

if __name__ == "__main__":
    main()