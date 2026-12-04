def tribonacci(signature, n):
    resultado = signature[:n]
    while len(resultado) < n:
        resultado.append(resultado[-1] + resultado[-2] + resultado[-3])
    return resultado
print(tribonacci([1, 1, 1], 10))