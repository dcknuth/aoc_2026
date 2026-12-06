# Advent of Code day 4
from time_it import time_it
from itertools import product

filename = "day05.txt"

with open(filename) as f:
    ls = f.read().strip().split('\n')

@time_it
def part1():
    buttons = [s.strip('[]') for s in ls[0].split()]
    results = set(['0'])
    for presses in product(buttons, repeat=3):
        display = '0'
        for press in presses:
            if len(press) == 1:
                if display == '0':
                    display = press
                else:
                    display = display + press
                results.add(display)
            elif '*' in press:
                i = int(display)
                display = f"{int(press[1:]) * i}"
                results.add(display)
            elif '/' in press:
                i = int(display)
                display = f"{i // int(press[1:])}"
                results.add(display)
            elif '->' in press:
                display = display.replace(press[0], press[3])
                results.add(display)
            elif press == 'oct':
                display = f"{format(int(display), "o")}"
                results.add(display)
            elif press == 'bksp':
                if len(display) == 1:
                    display = '0'
                else:
                    display = display[:-1]
                results.add(display)
            else:
                print("Error: unknown press")
    return(sum([int(x) for x in results]))

@time_it
def part2():
    buttons = [s.strip('[]') for s in ls[0].split()]
    results = set(['0'])
    new_results = results.copy()
    while len(new_results) > 0:
        next_new = set()
        for result in new_results:
            for press in buttons:
                display = result
                if len(press) == 1:
                    if display == '0':
                        display = press
                    else:
                        if len(display) < 4:
                            display = display + press
                    if display not in results:
                        next_new.add(display)
                elif '*' in press:
                    i = int(display)
                    if len(f"{int(press[1:]) * i}") < 5:
                        display = f"{int(press[1:]) * i}"
                        if display not in results:
                            next_new.add(display)
                elif '/' in press:
                    i = int(display)
                    display = f"{i // int(press[1:])}"
                    if display not in results:
                        next_new.add(display)
                elif '->' in press:
                    display = display.replace(press[0], press[3])
                    if display not in results:
                        next_new.add(display)
                elif press == 'oct':
                    if len(f"{format(int(display), "o")}") < 5:
                        display = f"{format(int(display), "o")}"
                        if display not in results:
                            next_new.add(display)
                elif press == 'bksp':
                    if len(display) > 1:
                        display = display[:-1]
                    if display not in results:
                        next_new.add(display)
                else:
                    print("Error: unknown press")
        new_results = next_new.copy()
        results = results.union(next_new)
    return(sum([int(x) for x in results]))

print(part1())
print(part2())
