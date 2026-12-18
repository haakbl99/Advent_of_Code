import math

data = []
with open("data.txt", "r") as f:
    for line in f.readlines():
        data.append(line.strip())
q_marks = 0
'''
for line in data:
    for c in line:
        if c == "?":
            q_marks += 1
'''
#target i sample: 16
# 3 + 2 + 5 + 4 + 1 + 1



def check_c(from_data, from_guess):
    if from_data == from_guess:
        return True
    if from_data == "?":
        return True
    return False

def check_str_with_subst(str, substring):
    lsubsstr = len(substring)
    segments = math.ceil(len(str) / lsubsstr)

    for c in range(segments):
        huh = str[c*lsubsstr:c*lsubsstr+lsubsstr]
        for i in range(len(huh)):
            if not check_c(huh[i], substring[i]):
                return False
    return True

def get_non_qmarks_and_idxes(linje):
    non_qmark = []
    non_qmark_idx = []
    uniques = 0
    for c in range(0, len(linje)):
        if linje[c] != "?":
            if linje[c] not in non_qmark:
                uniques += 1
            non_qmark.append(linje[c])
            non_qmark_idx.append(c)
    return non_qmark, non_qmark_idx, uniques


def and_strings(str1, str2):
    str1 = list(str1)
    str2 = list(str2)
    for i in range(len(str1)):
        if i >= len(str2):
            break
        if str1[i] == "?":
            str1[i] = str2[i]
    return "".join(str1)

def check_thingy(linje):
    instructions = 0
    linefails = []
    linelen = len(linje)
    non_qmark, non_qmark_idx, uniques = get_non_qmarks_and_idxes(linje)
    if uniques <= 1:
        #print("+ 1 instructions")
        return 1, "?"
    #print("string: ", linje)
    success = False
    for c in range(uniques, linelen):
        subst = linje[:c]
        remaining = linje[c:]
        #print("subst: " + subst + " ,remaining: " + remaining)
        anded = and_strings(subst, remaining)
        other_way = and_strings(remaining, subst)
        #print("anded: " + anded)
        reversed = anded[::-1]
        if check_str_with_subst(linje, anded) or check_str_with_subst(linje, anded[::-1]):
            # print("found it!")
            #print(anded)
            instructions += len(anded)
            #print("+ ", len(anded), " instructions")
            success = True
            return len(anded), anded

    return linelen, linje
def get_unique_letters(linje):
    unique_letters = []
    for letter in linje:
        if letter != "?" and letter not in unique_letters:
            unique_letters.append(letter)
    return unique_letters

def find_thingy_v2(linje):
    possible_sequence = linje
    for i in range(1,len(possible_sequence)):
        segments = math.ceil(len(linje)/(i+1))
        possible_valid = possible_sequence[:i]
        l_p_v = len(possible_valid)
        #print(possible_valid)
        for j in range(0, len(linje), l_p_v):
            possible_valid = and_strings(possible_valid, linje[j:j+l_p_v])
            #print(possible_valid)
        if check_str_with_subst(linje, possible_valid):
            return len(possible_valid), possible_valid
    return len(possible_sequence), possible_sequence


part_test_inputs = [
    [
        ('rgbrgbrgbr', 3),
        ('?rv', 2),
        ('o??v???y', 5),
        ('??bg?v??', 4),
        ('??b?????', 1),
        ('???', 1),
        ('vrv', 2),
        ('????r?o?', 3),
        ('o???b?g', 5),
        ('??oyo??v', 6),
        ('??b?g', 3),
        ('??v?gg??', 4),
        ('yrrorrrrrrrrrrrrrrrrrrrrrrrrrrrrr?', 33),
        ('rorov', 5),
        ('o?rr???', 4),
        ('bvb', 2),
        ('gbbrgg', 5),
        ('ygory', 4),
        ('roygbv', 6),
        ('?gor', 3),
        ('g?', 1),
        ('vo', 2),
        ('?v??v?', 1),
        ('org???o', 3),
        ('bb???', 1),
        ('bbv', 3),
        ('???vo?', 2),
        ('r', 1),
        ('?', 1),
        ('r?r?r', 1),
        ('r?g?r', 3),
        ('r???g', 3),
        ('?rg?', 2),
        ('rgbr', 3),
        ('ryvrg???', 5),
        ('oybo??g', 7),
        ('yvy?y?', 2),
    ]
]
'''
for entry in part_test_inputs[0]:
    result, string  = find_thingy_v2(entry[0])
    target =  entry[1]
    if result != target:
        print("calcstring: ", string)
        print("real string", entry[0])
        print("result: ", result, " target: ", target)
'''
sum_instructions = 0
for line in data:
    result, string = find_thingy_v2(line)
    sum_instructions += result
print(sum_instructions)
#print(find_thingy_v2("???vo?"))