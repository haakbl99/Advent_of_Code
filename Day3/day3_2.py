from cmath import sqrt


data = []
with open("data.txt", "r") as f:
    for line in f.readlines():
        data.append(line.strip())

pound_coords = []
for i in range(len(data)):
    for j in range(len(data[i])):
        if data[i][j] == "#":
            pound_coords.append((i, j))

def add_vects(edge, complement):
    final = tuple(map(lambda x, y: x + y, edge, complement))
    return final

def validate(vect):
    for i in vect:
        if i < 0:
            return False
    return True

'''
pound_count = 0
for line in data:
    for entry in line:
        if entry == "#":
            pound_count += 1
print(pound_count==len(pound_coords))
'''
## the pound count is correct
'''
1 2 3 4 5
# . @ . # 1
# . # . @ 2
. @ # . . 3
# # . @ # 4
# . # . # 5
'''
squares = 0
for tree in pound_coords:
    br_trees = []
    for i in range(tree[0], len(data)):
        for j in range(tree[1]+1, len(data[i])):
            if i == tree[0] and j == tree[1]:
                continue
            if data[i][j] == "#":
                br_trees.append([i-tree[0], j-tree[1]])
    #print("tree ", tree)
    '''
    . @ . .
    . . . @
    @ . . .
    . . @ .
    
    . # . . .
    . . . . #
    . . . . .
    # . . . .
    . . . # .
    
    . . @ . .
    . . . . .
    @ . . . @
    . . . . .
    . . @ . .
    
    . . . @ .
    @ . . . .
    . . . . .
    . . . . @
    . @ . . .
    
    . . # . . . .
    . . . . # . .
    . # . . . . #
    . . . # . . .
    # . . . . # .
    . . # . . . .
    . . . . # . .

    '''
    for edge in br_trees:
        complement = edge[::-1]
        complement[1] *= -1
        final = add_vects(edge, complement)
        complement_coord = add_vects(tree, complement)
        final_coords = add_vects(tree, final)
        if not validate(complement_coord) or not validate(final_coords):
            continue
        try:
            if data[tree[0]+complement[0]][tree[1]+complement[1]] == "#":
                if data[tree[0]+final[0]][tree[1]+final[1]] == "#":
                    squares += 1
                    print(tree, final_coords)
        except IndexError:
            continue
    #print(tree, squares)

print(squares)