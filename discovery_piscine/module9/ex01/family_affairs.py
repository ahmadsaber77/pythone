#!/usr/bin/env python3

def find_the_redheads(family):

    def is_red(person):
        return person[1] == "red"

    result = filter(is_red, family.items())

    names = list(person[0] for person in result)

    return names


dupont_family = {
    "florian": "red",
    "marie": "blond",
    "virginie": "brunette",
    "david": "red",
    "franck": "red"
}

print(find_the_redheads(dupont_family))
