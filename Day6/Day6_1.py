from collections import deque



def load_data(nam):
    data = []
    with open(nam) as f:
        for line in f.readlines():
            string = line.strip()
            entry = string.split('-')
            entry[1] = entry[1].split(',')
            left_light = Light(int(entry[0]))
            right_lights = [Light(int(x)) for x in entry[1]]
            if left_light in data:
                left_light = data.pop(data.index(left_light))
            for r_light in right_lights:
                if r_light in data:
                    left_light.connect_to(data[data.index(r_light)])
                else:
                    left_light.connect_to(r_light)
                    data.append(r_light)
            data.append(left_light)
    print("loaded data!")
    return data

class Light:
    def __init__(self, name: int):
        if not isinstance(name, int):
            raise TypeError('name must be an integer')
        self.name = name
        self.edges = []
    def connect_to(self, light: Light):
        self.edges.append(light)
        light.connect_ack(self)
        if len(self.edges) > 4:
            raise IndexError("I can only connect to 4 other lights")

    def connect_ack(self, other : Light):
        if other in self.edges:
            return True
        self.edges.append(other)
        if len(self.edges) > 4:
            raise IndexError("I can only connect to 4 other lights")
        return True
    def __repr__(self):
        return f"Light ({self.name})"

    def __eq__(self, other):
        if not isinstance(other, Light):
            return False
        return self.name == other.name

    def __hash__(self):
        return hash(self.name)

    def __gt__(self, other):
        if not isinstance(other, Light):
            return False
        return self.name > other.name
    def get_edges(self):
        return self.edges
    def get_edgecount(self):
        return len(self.edges)
    

class Grid:
    def __init__(self, lights: list[Light]):
        for light in lights:
            if not isinstance(light, Light):
                raise TypeError(f'light must be an instance of Light, wrong type at {lights.index(light)}')
        self.lights = lights
        self.corners = []
        for light in self.lights:
            if len(light.get_edges()) == 2:
                self.corners.append(light)
        self.grid = self._build_grid()
    def get_corners(self):
        return self.corners

    def _find_other_corners(self, start):
        neighbors = start.get_edges()
        sides = []
        for neighbor in neighbors:
            visited = [start]
            current = neighbor
            while True:
                visited.append(current)
                if current in self.corners:
                    break

                children = current.get_edges()
                next_node = None
                for child in children:
                    if child not in visited and child.get_edgecount() == 3:
                        next_node = child
                    if child in self.corners and child not in visited:
                        next_node = child
                current = next_node
            sides.append(visited)
        return sides[0], sides[1]

    def cornerfinder(self):
        return self._find_other_corners(self.corners[0])

    def _build_grid(self, verbose=False):
        top, side  = self.cornerfinder()
        if top == side:
            return False
        visited = top.copy()
        visited += side.copy()
        grid = [top]
        for i in range(1,len(top)):
            row = [side[i]]
            for j in range(len(side)-1):
                row.append(None)
            grid.append(row)

        for i in range(1,len(top)):
            for j in range(1,len(side)):
                nodes = list(set(grid[i-1][j].get_edges()) & set(grid[i][j-1].get_edges()))
                unvisited = [i for i in nodes if i not in visited]
                try:
                    visited.append(unvisited[0])
                except IndexError:
                    print("huh")
                grid[i][j] = unvisited[0]
        if verbose:
            for row in grid:
                print(row)
        return grid
    def index(self, light: Light, verbose=False):
        indices = [
            (r,c)
            for r, row in enumerate(self.grid)
            for c, val in enumerate(row)
            if val == light
        ]
        if verbose:
            print(indices)
        return indices





#og_len = len(data)
#print(og_len)
def single_pass(dataframe, singles):

    for entry in dataframe:
        if len(entry[1]) == 1:
            singles.append(entry[0])
            dataframe.remove(entry)
        for element in entry[1]:
            if element in singles:
                entry[1].remove(element)
    return dataframe, singles
if __name__ == '__main__':
    singles = []
    while len(data) > 1:
        dataframe, singles = single_pass(data, singles)
        print(len(dataframe))

