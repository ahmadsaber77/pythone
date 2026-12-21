#!/usr/bin/env python3

import sys

if len(sys.argv) != 3:
    print("none")

else:
    first = int(sys.argv[1])
    second = int(sys.argv[2])

    if first < second:
        number = list(range(first, second + 1))
        print(number)
    else:
        print("none")
