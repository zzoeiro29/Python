from rich import print
from rich.panel import Panel
# minha versao ez
class Gamer:

    def __init__(self, nome, nick):
        self.nome = nome
        self.nick = nick
        self.jogos = []

    def add_favoritos(self, jogo : str):
        self.jogos.append(jogo)

    def ficha(self):
        conteudo = f"Nome real: {self.nome}"
        conteudo += "\nJogos favoritos:"
        for i in range (0, len(self.jogos)):
            conteudo += f"\n :video_game: [blue]{self.jogos[i]}[/]"
        painel = Panel(conteudo , title=f"Jogador <{self.nick}>" , width=40)
        print(painel)

j1 = Gamer("Fabricio da silva", "CAÇADOR DE BUCETA")
j2 = Gamer("Oliveira", "SKIBIDI")
j1.add_favoritos("mario BRUHHS")
j1.add_favoritos("SONICS")
j2.add_favoritos("otaria games")
j2.add_favoritos("Pitbull lava chato")
j1.ficha()
j2.ficha()

