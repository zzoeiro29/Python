#Declaraçao de classe

class Ganfanhoto: # por padrao é melhor o usar o nome da class em letra maiuscula; class é para classes
    #class é o molde
    def __init__(self): # metodo construtor
        #Atributos de instancia
        self.nome = ""
        self.idade = 0

    #Metodos de instancia
    def aniversario(self):
        self.idade += 1 # Ou  self.idade =  self.idade + 1

    def mensagem(self):
        return f"{self.nome} é Gafanhoto(a) e tem {self.idade} anos de idade"

#Declaraçao de objetos

#self é neste caso o g1; o self é quem chama
#PRIMERIO OBJETO
g1 = Ganfanhoto() # objeto ; () chamada metodo constructor
g1.nome = "Maria" # atributo do nome é maria
g1.idade = 20 # atributo da idade é 20
g1.aniversario()
print(g1.mensagem()) # executa o metodo defenido na class

#self é neste caso o g2
#SEGUNDO OBJETO
g2 = Ganfanhoto()
g2.nome = "Mauro"
g2.idade = 53
g2.aniversario()
print(g2.mensagem()) # executa o metodo defenido na class