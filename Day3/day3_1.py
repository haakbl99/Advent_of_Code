data = []
with open("test196", "r") as f:
    for line in f.readlines():
        data.append(line.strip())


poundcount = 0
rel_pounds_linewise = []
for i in range(len(data)):
    rel_pounds_on_line = []
    for j in range(len(data[i])):
        if data[i][j] == "#":
            relative_idx = []
            tmp_line = data[i][j:]
            for k in range(len(tmp_line)):
                if tmp_line[k] == "#":
                    relative_idx.append(((i,j),k))
            rel_pounds_on_line.append(relative_idx)
    rel_pounds_linewise.append(rel_pounds_on_line)
squares = 0
for line in rel_pounds_linewise:
    for pound in line:
        for entry in pound:
            if entry[1]==0:
                continue
            try:
                if data[entry[0][0]+entry[1]][entry[0][1]+entry[1]] == "#" and data[entry[0][0]+entry[1]][entry[0][1]] == "#":
                    squares += 1
            except IndexError:
                pass
print(squares)

#44 + 91