data = []
with open("sample.txt", "r") as file:
    for line in file:
        data.append(line.strip().split(" "))
for line in data:
    print(line)


for line in data:
    string = ""
    if line[2] == "between":
        string = "between"
    elif line[2] == "at":
        string = "known"
    elif line[-2] == "from":
        string = "from"
    if line[0] == "SHOVEL":
        string += ", SHOVEL"

    print(string)
