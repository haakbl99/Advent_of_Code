import math
from unittest import case

#[oct] [*5] [bksp] [1->9] [6] [*7] [0->7] [/3] [1]
initial_commands = ['6','0->7','1']
commands = ['oct', '*5', 'bksp', '1->9', '6','*7','0->7','/3','1']


def to_num(liste):
    tmp = liste.copy()
    if tmp == []:
        return 0
    return int(float("".join(tmp)))

def to_list(num):
    return list(str(num))

def set_num(liste, num1, num2):
    tmp = liste.copy()
    for i in range (len(tmp)):
        if tmp[i] == str(num1):
            tmp[i] = str(num2)
    return tmp

def append_number(liste, number):
    tmp = liste.copy()
    tmp.append(str(number))
    if tmp[0] == '0':
        tmp = tmp[1:]
    if len(tmp) > 4:
        return liste
    return tmp

def mul(liste, number):
    tmp = liste.copy()
    numeric = to_num(tmp)
    numeric = numeric * number
    listrep = to_list(numeric)
    if len(listrep) > 4:
        return liste
    return listrep

def div(liste, number):
    tmp = liste.copy()
    numeric = to_num(tmp)
    numeric = math.floor(numeric / number)
    return to_list(numeric)

def bksp(liste):
    tmp = liste.copy()
    if len(tmp) <= 1:
        return ['0']
    tmp.pop()
    return tmp

def octal(l):
    octo = oct(to_num(l))
    listrep = list(octo[octo.index('o')+1:])
    if len(listrep) > 4:
        return l
    return listrep

def command(command, liste):
    # [oct] [*5] [bksp] [1->9] [6] [*7] [0->7] [/3] [1]
    match command:
        case 'oct':
            value = octal(liste)
            return value
        case '*5':
            value = mul(liste, 5)
            return value
        case 'bksp':
            value = bksp(liste)
            return value
        case '1->9':
            value = set_num(liste, 1, 9)
            return value
        case '6':
            value = append_number(liste, 6)
            return value
        case '*7':
            value = mul(liste, 7)
            return value
        case '0->7':
            value = set_num(liste, 0, 7)
            return value
        case '/3':
            value = div(liste, 3)
            return value
        case '1':
            value = append_number(liste, 1)
            return value
    return False
# #[oct] [*5] [bksp] [1->9] [6] [*7] [0->7] [/3] [1]


if __name__ == "__main__":
    unique_nums = []
    biggest_num = 0
    for command_1 in initial_commands:
        starting_number = ['0']
        number = command(command_1, starting_number)
        for command_2 in commands:
            number_2 = command(command_2, number)
            for command_3 in commands:
                number_3 = command(command_3, number_2)
                numeric_3 = to_num(number_3)
                if numeric_3 not in unique_nums:
                    unique_nums.append(numeric_3)

    print(sum(unique_nums))