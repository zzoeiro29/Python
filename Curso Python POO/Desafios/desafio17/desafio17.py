# minha versao
from rich import print
from rich.panel import Panel
class Produto:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco

    def etiqueta(self):
        print(Panel(f"{self.nome:^30}\n{"." * 30}\n {self.preco:^30}", title="Produto" , width=35, ))
p1 = Produto("Iphone 17", 2000)
p2 = Produto("PC", 4000)
p1.etiqueta()
p2.etiqueta()