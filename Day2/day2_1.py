
with open("program.txt") as f:
    program = f.read()

#print(program)
#print(type(program))

def test_program(program):
    pattern = "roygbvroygbv"
    plist = list(pattern)
    idx = 0
    current = 'r'
    steps = 0
    for i in range(len(program)):
        next = program[i]
        if current == next:
            steps += 6
        else:
            steps += pattern[pattern.index(current):].index(next)
        current = next
    print(steps)
test_program(program)
