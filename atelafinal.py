import estruturapersonagem
import corredores

def fim(jogador1, jogadorPC):
    if jogador1.pontos > jogadorPC.pontos:
        print(f"O {jogador1} foi o vencedor!")
    elif jogador1.pontos < jogadorPC.pontos:
        print(f"O {jogadorPC} foi o vencedor")
    elif jogador1.pontos == jogadorPC.pontos:
        print(f"O {jogador1} e o {jogadorPC} empataram!")