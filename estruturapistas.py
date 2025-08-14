import corredores
import estruturadado
import estruturapersonagem
import random

class Pistas:
    @staticmethod
    def Reta(jogador1, jogadorPC, jogadaPC, jogada1):
        jogador1.velocidade += jogada1
        jogadorPC.velocidade += jogadaPC
        if jogada1 > jogadaPC:
            jogador1.pontos += 1
            print(f"{jogador1} ganhou a rodada!")
        elif jogada1 < jogadaPC:
            jogadaPC.pontos += 1
            print(f"{jogadorPC} ganhou a rodada!")
        else:
            print(f"Empate!")

    @staticmethod
    def curva(jogador1, jogadorPC, jogada1, jogadaPC):
        jogador1.manobrabilidade += jogada1
        jogadorPC.manobrabilidade += jogadaPC
    
        if jogada1 > jogadaPC:
            jogador1.pontos += 1
            print(f"{jogador1} venceu a rodada!")

        elif jogada1 < jogadaPC:
            jogadorPC.pontos += 1
            print(f"{jogadorPC} ganhou a rodada!")
        else:
            print(f"{jogador1} e {jogadorPC} empataram!")

    @staticmethod
    def confronto(jogador1, jogadorPC, jogada1, jogadaPC):
        jogador1.poder += jogada1
        jogadorPC.poder += jogadaPC
        if jogada1 > jogadaPC:
            jogadorPC.pontos - 1
            print(f"{jogador1} ganhou a rodada!")

        elif jogada1 < jogadaPC:
            jogador1.pontos - 1
            print(f"{jogadorPC} venceu a rodada!")

        else:
            print(f"{jogador1} e {jogadorPC} empataram!")

    @staticmethod
    def escolherpistas(jogador1, jogadorPC):
        jogada1, jogadaPC = estruturadado.dado.jogadadedado(jogador1, jogadorPC)
        pistas = [ Pistas.Reta, Pistas.curva, Pistas.confronto]
        escolherpista = random.choice(pistas)
        return escolherpista

print(Pistas.escolherpistas)


    