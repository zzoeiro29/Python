def same_structure_as(original,other):
    if len(original) != len(other):
        return False
    for i in range(len(original)):
        if type(original[i]) == list and type(other[i]) == list:
            if not same_structure_as(original[i],other[i]):
                return False
        elif type(original[i]) == list or type(other[i]) == list:
            return False
    return True

print(same_structure_as([[1,1],1],[2,[2,2]]))