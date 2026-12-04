def product_fib(_prod):
    lista = []
    a,b = 0, 1
    while a * b < _prod:
        a,b = b, a + b
    if a * b == _prod:
        lista.append(a)
        lista.append(b)
        lista.append(True)
        return lista
    else:
        lista.append(a)
        lista.append(b)
        lista.append(False)
        return lista
print(product_fib(4895))