from rich import print
# fiz sozinho porra sou um genio pega na minha pika é os guri de sapucaia do sul
class Caneta:
    def __init__(self, cor, tampada = False):
        self.cor = cor.lower()
        self.tampada = tampada

    def destampar(self):
        self.tampada = True

    def quebrar_linha(self, n):
        print(n * "\n", end="") # fdp do caralho terminal de merda

    def escrever(self, escrever):
        cor_escolhida = ""
        dic = { "azul" : "[blue]" , "vermelho" : "[red]", "verde" : "[green]"}
        if self.cor not in dic.keys():
            return None
        if self.tampada:
            for k, v in dic.items():
                if k == self.cor:
                    cor_escolhida += v
            print(f"{cor_escolhida}{escrever}[/] ")
        else:
            print("A caneta esta tampada")

c1 = Caneta("vermelho")
c2 = Caneta("Azul")
c1.destampar()
c2.destampar()
c1.escrever("skibidi")
c1.quebrar_linha(2)
c2.escrever("sou um genio vai tomando")
