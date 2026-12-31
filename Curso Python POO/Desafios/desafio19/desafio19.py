# fds papo 10 n tou a fim
class Livro:
    def __init__(self, titulo, paginas = 1):
        self.nome = titulo
        self.paginas = paginas
        print(f"Voce acabou de abrir o livro {self.nome} que tem 20 paginas no total. Voce esta na pagina 1")

    def avancar(self, pagina):
       n = 1
       n += pagina
       for i in range(2, n):
           print(f"Pag{i} > ", end="")
           if i > 20:
               break
       if n > 20:
          print(f"Voce avançou {pagina} e agora esta na pagina {n}")
          print(f"Voce chegou ao final do livro {self.nome}")
       else:
          print(f"Voce avançou {pagina} e agora esta na pagina {n}")



l1 = Livro("10 coisas que eu aprendi", 20)
l1.avancar(5)
l1.avancar(21)