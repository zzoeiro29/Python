def simple_assembler(program):
    registers = {}
    i = 0
    while i < len(program):
        instrucao = program[i].split()
        if instrucao[0] == "mov":
            try:
                valor = int(instrucao[2])
            except ValueError:
                valor = registers[instrucao[2]]
            registers[instrucao[1]] = valor
        elif instrucao[0] == "inc":
            registers[instrucao[1]] += 1
        elif instrucao[0] == "dec":
            registers[instrucao[1]] -= 1
        elif instrucao[0] == "jnz":
            try:
                condicao = int(instrucao[1])
            except ValueError:
                condicao = registers[instrucao[1]]
            try:
                salto = int(instrucao[2])
            except ValueError:
                salto = registers[instrucao[2]]
            if condicao != 0:
                i += salto
            else:
                i += 1
            continue
        i += 1
    return registers
print(simple_assembler(["mov a 5", "inc a", "dec a", "dec a", "jnz a -1", "inc a"]))