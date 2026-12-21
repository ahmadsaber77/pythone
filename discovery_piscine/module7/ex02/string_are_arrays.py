#!/usr/bin/env python3

import sys

z = ""

if len(sys.argv) == 2:
    word = sys.argv[1]

    for char in word:
        if char == "z":
            z += char

    if z == "":
        print("none")
    else:
        print(z)

else:
    print("none")
