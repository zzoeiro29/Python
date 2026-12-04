def binary_array_to_number(arr):
    resultado = 0
    for i in range(0, len(arr)):
        resultado = resultado * 2 + arr[i]
    return resultado
print(binary_array_to_number([1, 0, 0, 1]))