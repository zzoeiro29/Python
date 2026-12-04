def create_dict(keys, values):
    ex = {}
    if len(keys) > len(values):
        for e in range(0, len(keys)):
            if keys[e] == keys[-1]:
                ex[keys[e]] = None
            else:
                ex[keys[e]] = values[e]
    elif len(keys) < len(values):
        for e in range(0, len(values)):
            if values[e] == values[-1]:
                return ex
            else:
                ex[keys[e]] = values[e]
    else:
        for e in range(0, len(keys)):
            ex[keys[e]] = values[e]
    return ex

print(create_dict(['a', 'b', 'c'], [1, 2, 3,4]))
"""
def create_dict(keys, values):
    ex = {}
    for e in range(len(keys)):
        if e < len(values):                  # existe valor nesta posição?
            ex[keys[e]] = values[e]
        else:
            ex[keys[e]] = None        # o que se guarda quando não há valor?
    return ex

print(create_dict(['a', 'b', 'c'], [1, 2, 3, 4]))   # {'a': 1, 'b': 2, 'c': 3}

"""