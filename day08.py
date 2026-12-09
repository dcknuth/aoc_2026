# Advent of Code day 8
from time_it import time_it

filename = "day08.txt"

with open(filename) as f:
    ls = f.read().strip().split('\n')

@time_it
def part1():
    seed, pw_start, pw_len = ls
    _, seed = seed.split(': ')
    _, pw_start = pw_start.split(': ')
    _, pw_len = pw_len.split(': ')
    pw_start = int(pw_start)
    pw_len = int(pw_len)
    code = seed
    n = 1
    long_enough = False
    while not long_enough:
        extend_by = []
        for i in range(n+(n-2), n-2, -1):
            extend_by.append(code[i])
        code = code + ''.join(extend_by)
        n += 1
        if len(code) >= pw_start + pw_len:
            long_enough = True
    return(code[pw_start-1:(pw_start-1)+pw_len])

# formula for given index
from math import isqrt

def digit(n, seed_len):
    while n >= seed_len:
        m = n - seed_len
        k = (isqrt(8*m + 1) + 1) // 2
        j = m - k*(k-1)//2
        n = 2*k - 2 - j
    return n

@time_it
def part2():
    seed, pw_start, pw_len = ls
    _, seed = seed.split(': ')
    _, pw_start = pw_start.split(': ')
    _, pw_len = pw_len.split(': ')
    pw_start = int(pw_start)
    pw_len = int(pw_len)
    seed_len = len(seed)
    n = (100000000000000-1) + pw_start
    pw = []
    for i in range(pw_len):
        seed_index = digit(n+i, seed_len)
        pw.append(seed[seed_index])
    return(''.join(pw))

print(part1())
print(part2())
