from Day6_1 import load_data, Light, Grid

data = load_data("data.txt")
sorted_data = sorted(data)

grid = Grid(data)

grid.index(Light(1), verbose=True)
print(grid.grid[27][4])

a = grid.index(Light(2), verbose=True)
print(grid.grid[a[0][0]][a[0][1]])

b = grid.index(Light(3), verbose=True)
print(grid.grid[b[0][0]][b[0][1]])

c = grid.index(Light(2026), verbose=True)