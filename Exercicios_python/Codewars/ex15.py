def generate_hashtag(s):
    if s == "":
        return False
    s = "#" + s
    resultado = s.title().replace(" ", "")
    if len(resultado) >= 140:
        return False
    return resultado
print(generate_hashtag("codewars is nice"))
