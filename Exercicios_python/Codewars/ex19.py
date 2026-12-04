def josephus(items,k):
    itens_ordenados = []
    pos = 0
    while len(items) > 0:
        pos = (pos + k - 1) % len(items)
        itens_ordenados.append(items.pop(pos))
    return itens_ordenados
print(josephus([1,2,3,4,5,6,7],3))