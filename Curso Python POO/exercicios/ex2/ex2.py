#Declaraçao de classe

class Ganfanhoto: # por padrao é melhor o usar o nome da class em letra maiuscula; class é para classes
    """
    Manual da classe  (mesma coisa com uma funçao)
    DOCSTRING
    Essa classe cria um gafanhoto, que é uma pessoa que tem o nome e idade
    Para cirar uma nova pessoa, use variavel = Gafanhoto(nome,idade)
    """
    #class é o molde
    def __init__(self, nome = "vazio", idade = 0): # metodo construtor; o parametro n e i começam com vazio e 0 se nao receberem valores
        #Atributos de instancia
        self.nome = nome # valore que veio por parametro
        # self.nome atributo da instancia
        self.idade = idade

    #Metodos de instancia
    def aniversario(self):
        self.idade += 1 # Ou  self.idade =  self.idade + 1

    #def mensagem(self):
    #    return f"{self.nome} é Gafanhoto(a) e tem {self.idade} anos de idade"

    #todo o objeto tem um metodo str que é o endereco na memoria, ou seja o __str__
    def __str__(self): # dunder meter
        return f"{self.nome} é Gafanhoto(a) e tem {self.idade} anos de idade"

    def __getstate__(self):
        return f"Estado: nome = {self.nome} ; idade = {self.idade}"

#Declaraçao de objetos

#self é neste caso o g1; o self é quem chama
#PRIMERIO OBJETO
g1 = Ganfanhoto("Maria", 17) # objeto ; () chamada metodo constructor
g1.aniversario()
#print(g1.mensagem()) # executa o metodo defenido na class
#print(g1.__doc__)
print(g1)
#print(g1.__dict__) # vai mostrar em forma de dicionario ; # Atributo
print(g1.__getstate__()) # vai mostrar em forma de dicionario; # Metodo ; pode ser personalizado pq é um metodo
print(g1.__class__) # vai mostrar o nome da class do objeto




#self é neste caso o g2
#SEGUNDO OBJETO
#g2 = Ganfanhoto("Mauro", 53)
#g2.aniversario()
#print(g2.mensagem()) # executa o metodo defenido na class
#print(g2)
#print(g2.__getstate__())
#g3 = Ganfanhoto()
#print(g3.mensagem()) # executa o metodo defenido na class