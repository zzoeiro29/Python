def brain_luck(code, program_input):
    fita = [0] * 5000
    ptr = 0
    i = 0
    saida = ""
    pos_entrada = 0
    while i < len(code):
        match code[i]:
            case ">":
                ptr += 1
            case "<":
                ptr -= 1
            case "+":
                 fita[ptr] = (fita[ptr] + 1) % 256
            case "-":
                 fita[ptr] = (fita[ptr] - 1) % 256
            case ".":
                saida += chr(fita[ptr])        # o valor da célula atual, como caractere
            case ",":
                fita[ptr] = ord(program_input[pos_entrada])   # o caractere da entrada em pos_entrada
                pos_entrada += 1
            case "[":
                if fita[ptr] == 0:
                    nivel = 1
                    while nivel > 0:
                        i += 1
                        if code[i] == "[":
                            nivel += 1
                        elif code[i] == "]":
                            nivel -= 1
                    i += 1
                return saida

print(brain_luck(',+[-.,+]', 'Codewars' + chr(255)))