from random import randint

# Classe Pai (super Classe)
class Personagem:
    def __init__(self,nome,vida):
        self.nome = nome
        self.__vida = vida

    
    # Getter (permite ler a vida)
    def get_vida(self):
        return self.__vida

    #Setter (aplica regras ao modificar a vida) 
    def set_vida(self, valor):
        if valor < 0:
            self.__vida = 0
        elif valor > 100:
            self.__vida = 100 
        else:
            self.__vida = valor
            
    vida = property(get_vida, set_vida)

    
    def atacar(self):
        print(f'{self.nome} realizou um ataque! ')

#Classe que herda de Personagem (Classe filho)
class Guerreiro(Personagem):
    def __init__(self,nome,vida,forca):
        super().__init__(nome,vida)
        self.forca = forca
    
    def atacar(self):
        ataque = self.forca - randint(0,30)
        print(f'{self.nome} golpeou com a espada causando {ataque} de dano')
        return max(0,ataque)


#Classe que também herda de Personagem 
class Mago(Personagem):
    def __init__(self,nome,vida,magia):
        super().__init__(nome,vida)
        self.magia = magia

    def atacar(self):
        ataque = self.magia - randint(0,30)
        print(f'{self.nome} lançou uma magia causando {ataque} de dano!')
        return max(0,ataque)

listaJogadores = []

for q in range(0, 2):
    classePersonagem = int(input("Digite [1] para Guerreiro\nDigite [2] para Mago:\nR:  "))
    nome = input("Digite o nome do seu Personagem: ")
    vida = int(input(f'{nome} possuirá Vida: '))

    if classePersonagem == 1:
        forca = int(input(f'{nome} possuirá Força: '))
        jogador = Guerreiro(nome, vida, forca)
    if classePersonagem == 2: 
        magia = int(input(f'{nome} possuirá inteligência: '))
        jogador = Mago(nome, vida,magia)

    listaJogadores.append(jogador)
    print("-" * 30)

jogador1 = listaJogadores[0]
jogador2 = listaJogadores[1]

while True:
    #Turno do jogador1
    if input(f'{jogador1.nome} deseja atacar? [S/N]: ') in "Ss":
        ataque = jogador1.atacar() #Polimorfismo
        jogador2.vida -= ataque
        print(f'{jogador2.nome} agora tem {jogador2.vida} de Vida!')
        print("-" * 30)

        if jogador2.vida <= 0:
            print(f'{jogador2.nome} está morto! Parabéns {jogador1.nome}, você venceu a batalha')
            break 
    else:
        print(f'{jogador1.nome} passou vez!')
        print("-" * 30)

    # Truno jogador2
    if input(f'{jogador2.nome} deseja atacar? [S/N]: ') in "Ss":
        ataque = jogador2.atacar() #Polimorfismo
        jogador1.vida -= ataque
        print(f'{jogador2.nome} agora tem {jogador1.vida} de Vida!')
        print("-" * 30)

        if jogador2.vida <= 0:
            print(f'{jogador1.nome} está morto! Parabéns {jogador2.nome}, você venceu a batalha')
            break 
    else:
        print(f'{jogador2.nome} passou vez!')
        print("-" * 30)

print("-"* 30)
print('-- FIM DE JOGO --')
print("-" * 30)

