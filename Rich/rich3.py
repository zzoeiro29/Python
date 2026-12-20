from rich import print
from rich.table import Table # cria uma tabela
tabela = Table(title="Tabela de preços")

tabela.add_column("nome", justify="right", style="red") # culunas
tabela.add_column("preço", justify="center", style="blue")
tabela.add_row("lapis", "R$1,50") # linhas
tabela.add_row("borracha", "R$5,00")

print(tabela)