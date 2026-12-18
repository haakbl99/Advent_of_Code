import day5_1 as day5

visited = ['0']

initial_commands = ['6','0->7','1']
commands = ['oct', '*5', 'bksp', '1->9', '6','*7','0->7','/3','1']
starting_point = ['0']
def is_visited(liste, instruction):
    tmp = liste.copy()
    if day5.command(instruction, tmp) in visited:
        return True
    return False

def search(liste, instruc):
    tmp = liste.copy()
    result = day5.command(instruc, tmp)
    visited.append(day5.to_num(result))
    for instruction in commands:
        if day5.to_num(day5.command(instruction, tmp)) not in visited:
            search(tmp, instruction)
            
for instruction in initial_commands:
    search(starting_point, instruction)

print(visited)