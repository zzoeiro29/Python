# versao gunabara
from rich import inspect
from rich import print

class Funcionario:
    #atributos de classe
    empresa = "Curso em Video" # serve para todos os objetos da mesma class

    def __init__(self, nome, setor, cargo):
        self.nome = nome
        self.setor = setor
        self.cargo = cargo

    def apresetacao(self) -> str: # essa funçao retorna uma str
        return f":handshake: Ola sou [blue]{self.nome}[/] e sou {self.cargo} do setor de {self.setor} da empresa {Funcionario.empresa}"
        # Funcionario.empresa é pelo o nome do atributo da class
        # ou self.__class__.empresa


#Funcionario.empresa = "Hostnet"
c1 = Funcionario("Maria", "admistraçao", "Corna")
#c1.empresa = "Estodonauta" # criou um atributo dentro no objeto que n é o mesmo do atributo da class
print(c1.apresetacao())
c2 = Funcionario("Pedro", "Ti", "NIGGER")
print(c2.apresetacao())
inspect(c1, methods=True)
#inspect(c2, methods=True)