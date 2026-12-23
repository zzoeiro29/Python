from rich import print
from rich.panel import Panel
class Churrasco:
    def __init__(self, nome, pessoas):
        self.nome = nome
        self.pessoas = pessoas

    def analisar(self):
        carne_recomendada = self.pessoas * 0.4
        custo_total = carne_recomendada * 82.40
        Quanto_pessoa_paga = custo_total / self.pessoas
        conteudo = f"Analisando [green]{self.nome}[/] com [blue]{self.pessoas} convidados[/]"
        conteudo += f"\nCada participante comerá 0.4kg e cada Kg custa R$82.40"
        conteudo += f"\nRecomendo [blue]comprar {carne_recomendada:.4f}kg[/] de carne"
        conteudo += f"\nO custo total será de [green]R${custo_total:.2f}[/]"
        conteudo += f"\nCada pessoa pagara [yellow]R${Quanto_pessoa_paga:.2f}[/] para participar"
        etiqueta = Panel(conteudo, title=f"{self.nome}", width=100)
        print(etiqueta)

c1 = Churrasco("Churras dos guri",  15)
c1.analisar()
#Considere
#consumo padrao: 400g por pessoa
#Preço: R$82,40kg