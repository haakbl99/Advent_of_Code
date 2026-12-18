from cmath import sqrt

data = []
with open("test196", "r") as f:
    for line in f.readlines():
        data.append(line.strip())

pound_coords = []
for i in range(len(data)-1):
    for j in range(len(data[i])):
        if data[i][j] == "#":
            pound_coords.append([i, j])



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
# . # . # 1
# . # . # 2
. # # . . 3
# # . # # 4
# . # . # 5
'''

vector_dicts = []
for coord in pound_coords:
    from_one = []
    absolutes = []
    for other_coord in pound_coords:
        if other_coord == coord:
            continue
        y = other_coord[0] - coord[0]
        x = other_coord[1] - coord[1]
        from_one.append([y, x])
        absolutes.append(sqrt(abs(y)**2 + abs(x)**2))
    dict_entry = {"coord": coord, "from_one": from_one}
    vector_dicts.append(dict_entry)
print("calculated vectors!")
squares = 0
for point in vector_dicts:
    x_1 = point["coord"][1]
    y_1 = point["coord"][0]
    br_vectors = []
    eligible_bl = []
    for vector in point["from_one"]:
        if vector[0]>0 and vector[1]>0:
            br_vectors.append(vector)

    br_abs = [sqrt(x[0] ** 2 + x[1] ** 2) for x in br_vectors]

    for vector in point["from_one"]:
        if vector[0]<0 and vector[1]<0 and sqrt(vector[0] ** 2 + vector[1] ** 2) in br_abs:
            eligible_bl.append((vector, sqrt(vector[0] ** 2 + vector[1] ** 2)))
    vector_pairs = []
    for i in range(len(br_abs)):
        for left in eligible_bl:
            if br_abs[i] == left[1]:
                vector_pairs.append((br_vectors[i],left[0]))
    for pair in vector_pairs:
        y = pair[0][0] + pair[1][0]
        x = pair[0][1] + pair[1][1]
        if x != 0 and y != 0:
            if data[y_1+y][x_1+x] == "#":
                squares += 1


print(squares)


