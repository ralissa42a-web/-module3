#!/usr/bin/env python3

table = 0

while table <= 10:
    counter = 0
    line = "Table of " + str(table) + ":"

    while counter <= 10:
        line += " " + str(table * counter)
        counter += 1

    print(line)
    table += 1

