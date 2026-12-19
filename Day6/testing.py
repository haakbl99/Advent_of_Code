from Day6_1 import load_data, Light, Grid

data = load_data("data.txt")
sorted_data = sorted(data)

grid = Grid(data)
sides = grid.cornerfinder()
print(len(sides[0]))
print(len(sides[1]))
