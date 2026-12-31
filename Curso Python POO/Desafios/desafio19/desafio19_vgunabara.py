from rich import print

class Livro:
    def __init__(self, titulo, paginas):
        self.titulo = titulo
        self.total_paginas = paginas
        self.pagina_atual = 1

        print(f":open_book: [blue]Voce acabou de agir o livro [red]{self.titulo}[/] que tem [green]{self.total_paginas} paginas[/] no total. Voce agora esta na pagina [yellow]{self.pagina_atual}[/][/]")

    def avancar_paginas(self, qtd = 1):
        cont = 0
        for pg in range(0, qtd):
            if not self.fim_do_livro():
                self.pagina_atual += 1
                print(f"Pag{self.pagina_atual} :arrow_forward: ", end="")
                cont += 1
        print(f"[blue] Voce avançou {cont} paginas e agora esta na pagina [yellow]{self.pagina_atual}[/][/]")
        if self.fim_do_livro():
            print(f":closed_book: [red] voce chegou ao final do livro '{self.titulo}' [/]")


    def fim_do_livro(self) -> bool:
        if self.pagina_atual == self.total_paginas:
            return True
        else:
            return False
        # ou return True if self.pagina_atual == self.total_paginas else False




l1 = Livro("10 coisas que aprendi" , 20)
l1.avancar_paginas(5)
l1.avancar_paginas(10)
l1.avancar_paginas(50)