# minha versao
from rich import print
class Funcionario:
    def __init__(self, nome,setor,cargo): # __init__ é um metodo especial usado para inicializar um objeto quando crias uma classe.
    #É chamado automaticamente quando crias um objeto.
        self.nome = nome
        self.setor = setor
        self.cargo = cargo
    #metodo de apresentaçao
    def apresentacao(self):
        return f"Ola o meu nome é [blue]{self.nome}[/] o meu setor é dos {self.setor} e o meu cargo é ser um {self.cargo}"

f1 = Funcionario("Mario","GURI","Otario")
f2 = Funcionario("joao","GURI","jogador de codenames")
print(f1.apresentacao())
print(f2.apresentacao())



