# Advent of Code day 4
from time_it import time_it
from itertools import product

filename = "day04.txt"
colors = ['r', 'o', 'y', 'g', 'b', 'v']

with open(filename) as f:
    ls = f.read().strip().split('\n')

def FindMinCost(s):
    num_slots = s.count('?')
    min_cost = len(s)
    for codes in product(colors, repeat=num_slots):
        # replace ?s
        code_num = 0
        new_barcode = []
        for c in s:
            if c == '?':
                new_barcode.append(codes[code_num])
                code_num += 1
            else:
                new_barcode.append(c)
        new_barcode = ''.join(new_barcode)
        # now find min repeat
        for i in range(1, len(new_barcode)):
            if new_barcode[i] == new_barcode[0]:
                test_barcode = new_barcode[0:i]
                test_barcode = test_barcode * (len(s) // len(test_barcode) +1)
                test_barcode = test_barcode[0:len(s)]
                if test_barcode == new_barcode:
                    if i < min_cost:
                        min_cost = i
                    break
    return(min_cost)

@time_it
def part1():
    total_cost = 0
    for l in ls:
        print(f"Current barcode is {l}")
        c = l.count('?')
        if len(l) - c < 2:
            total_cost += 1
            print(1)
            continue
        l = l.rstrip('?') # we should not have to deal with ?s at the end
        cost = FindMinCost(l)
        print(cost)
        total_cost += cost
    print(f"Total min cost is {total_cost}")

def MyCompare(s1, s2):
    if s1 == s2:
        return(True)
    s1_pos = 0
    temp_s2 = [c for c in s2]
    s2_pos = 0
    while s1_pos < len(s1):
        if s1[s1_pos] == temp_s2[s2_pos] or s1[s1_pos] == '?':
            s1_pos += 1
            s2_pos = (s2_pos + 1) % len(temp_s2)
        elif temp_s2[s2_pos] == '?':
            temp_s2[s2_pos] = s1[s1_pos]
            s1_pos += 1
            s2_pos = (s2_pos + 1) % len(temp_s2)
        else:
            return(False)
    return(True)

@time_it
def part2():
    s = ''.join(ls)
    cost = 2
    while True:
        test_str = s[0:cost]
        if MyCompare(s, test_str):
            break
        else:
            cost += 1
    print(cost)

part1()
part2()
