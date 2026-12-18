import day5_1 as day5
from collections import deque
visited = []
unvisited = []
initial_commands = ['6','0->7','1']
commands = ['oct', '*5', 'bksp', '1->9', '6','*7','0->7','/3','1']
test_commands = ['9','*9','/2', '1->9', 'oct', 'bksp']


def test_command(command, liste):
    # ['9','*9','/2', '1->9', 'oct', 'bksp']
    match command:
        case 'oct':
            value = day5.octal(liste)
            return value
        case '*9':
            value = day5.mul(liste, 9)
            return value
        case 'bksp':
            value = day5.bksp(liste)
            return value
        case '1->9':
            value = day5.set_num(liste, 1, 9)
            return value
        case '9':
            value = day5.append_number(liste, 9)
            return value
        case '*7':
            value = day5.mul(liste, 7)
            return value
        case '/2':
            value = day5.div(liste, 2)
            return value
    return False


def is_visited(liste, instruction):
    tmp = liste.copy()
    if day5.to_num(day5.command(instruction, tmp)) in visited:
        return True
    return False

def BFS(start):
    queue = deque([start])
    visited = {start}

    while queue:
        current = day5.to_list(queue.popleft())

        for command in commands:
            neighbour = day5.to_num(day5.command(command, current))
            if neighbour not in visited:
                queue.append(neighbour)
                visited.add(neighbour)
    return visited

def test_BFS(start):
    queue = deque([start])
    visited = {start}

    while queue:
        current = day5.to_list(queue.popleft())

        for command in test_commands:
            neighbour = day5.to_num(test_command(command, current))
            if neighbour not in visited:
                queue.append(neighbour)
                visited.add(neighbour)
    return visited

outputs = BFS(0)
unique_list = list(dict.fromkeys(outputs))

print(sum(outputs))
print("diff: ", 35332647 - sum(outputs))