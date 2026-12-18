import day4_1 as d4
with open("data.txt") as f:
    data = "".join(f.read().strip().split("\n"))
print(data)

shortest, string = d4.find_thingy_v2(data)
print(shortest, string)