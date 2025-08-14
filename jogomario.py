import estruturadado
import corredores
import estruturapersonagem
import estruturapistas
import atelafinal
voltas = 0

def escolherpersonagem(jogador1, jogadorPC):
    jogador = (input("Qual jogador você gostaria de jogar?! /n Mário: 4 - Velocidade, 3 - Poder, 3 - Manobrabilidade /n Peach: 3 - velocidade, 2 - poder, 4 - manobrabilidade /n Yoshi: 2 - velocidade, 3 - poder, 4 - manobrabilidade /n Bowser: 5 - velocidade, 5 - poder, 2 - manobrabilidade /n Donkey Kong: 2 - velocidade, 5 - poder, 2 - manobrabilidade /n Luigi: 3 - velocidade, 4 - poder, 4 - manobrabilidade /n"))
    listapersonagem = ["mario", "peach", "yoshi", "bowser", "donkey kong", "luigi"]
    if jogador in listapersonagem:
        jogador1 = listapersonagem[jogador]
        jogador1.get_info()
        escolherpc = random.choice(list(listapersonagem.values()))
        jogadorPC = escolherpc
        jogadorPC.get_info()
    else:
        print("Escolha inválida! Tente novamente")
        return
    
while voltas < 5:
    nome_pista = estruturapistas.Pistas.escolherpistas()
    print(f"A pista escolhida foi {nome_pista}! /n")
    voltas += 1

    print(f"Já se foram {voltas} voltas!!")

atelafinal.fim(jogador1, jogadorPC)
