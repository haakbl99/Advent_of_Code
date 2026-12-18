import day2_1
with open("program.txt") as f:
    program = f.read()

pattern = "roygbv"


program = [pattern.index(x) if pattern.index(x) != 0 else 6 for x in program]
#print(program)
program.sort(reverse=True)
program = [pattern[x] if x != 6 else 'r' for x in program]
#print(program)

day2.test_program(program)
