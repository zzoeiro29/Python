from rich import print
from rich.panel import Panel
class Churrasco:
    # Atributos de Classe
    # :float significa que retorna valor float (n é para o codigo apenas para quem le
    consumo_padrao:float = 0.400 # cada pessoa come em emdia 400g de carne
    preco_kg:float = 82.40 # Cada kg de carne custa R$82.40

    def __init__(self, titulo, participantes):
        self.titulo = titulo
        self.participante = participantes

    def __str__(self):
        return f"Esse é {self.titulo} com {self.participante} pessoas participando"

    #METODOS
    def calcular_qtd_carne(self) -> float:
        return self.participante * Churrasco.consumo_padrao

    def calcular_custo_total(self) -> float:
        return self.calcular_qtd_carne() * self.__class__.preco_kg

    def calcular_custo_individual(self) -> float:
        return self.calcular_custo_total() / self.participante

    def analisar(self):
        conteudo = f"Analisando [green]{self.titulo}[/] com [blue]{self.participante} convidados[/]"
        conteudo += f"\nCada participante comerá {Churrasco.consumo_padrao} e cada Kg custa R${Churrasco.preco_kg:,.2f}"
        conteudo += f"\nRecomendo [blue]comprar {self.calcular_qtd_carne():.4f}kg[/] de carne"
        conteudo += f"\nO custo total será de [green]R${self.calcular_custo_total():.2f}[/]"
        conteudo += f"\nCada pessoa pagara [yellow]R${self.calcular_custo_individual():.2f}[/] para participar"
        painel = Panel(conteudo, title=self.titulo)
        print(painel)

c1 = Churrasco("Churrasco dos guri", 15)
c1.analisar()

c2 = Churrasco("Churrasco dos COLEGAS", 90)
c2.analisar()