from rich import print
from rich.panel import Panel
# minha versao ez
class Gamer:

    def __init__(self, nome, nick):
        self.nome = nome
        self.nick = nick
        self.jogos = []

    def add_favoritos(self, jogo):
        self.jogos.append(jogo)
        # ordenou
        self.jogos = sorted(self.jogos, key=str.lower)

    def ficha(self):
        conteudo = f"Nome real: [black on white]{self.nome}[/]"
        conteudo += "\nJogos favoritos:"
        for num, game in enumerate(self.jogos):
            conteudo += f"\n :video_game: [blue]{game}[/]"
        painel = Panel(conteudo, title=f"Jogador <{self.nick}>", width=40)
        print(painel)

j1 = Gamer("Fabricio da silva", "detonator")
j2 = Gamer("Oliveira", "SKIBIDI FAN K K K K")
j1.add_favoritos("mario BRUHHS")
j1.add_favoritos("SONICS")
j2.add_favoritos("WOMAN OF LOUÇA")
j2.add_favoritos("DANDOFORTNANIGHT")
j1.ficha()
j2.ficha()

