import corredores
import estruturadado
import estruturapersonagem
import random

class Pistas:
    @staticmethod
    def Reta(jogador1, jogadorPC, jogadaPC, jogada1):
        jogador1.velocidade += jogada1
        jogadorPC.velocidade += jogadaPC
        if jogador1.velocidade > jogadorPC.velocidade:
            jogador1.pontos += 1
            print(f"{jogador1} ganhou a rodada!")
        elif jogador1.velocidade < jogadorPC.velocidade:
            jogadaPC.pontos += 1
            print(f"{jogadorPC} ganhou a rodada!")
        else:
            print(f"Empate!")
        return 'Reta'

    @staticmethod
    def curva(jogador1, jogadorPC, jogada1, jogadaPC):
        jogador1.manobrabilidade += jogada1
        jogadorPC.manobrabilidade += jogadaPC
    
        if jogador1.manobrabilidade > jogadorPC.manobrabilidade:
            jogador1.pontos += 1
            print(f"{jogador1} venceu a rodada!")

        elif jogador1.manobrabilidade < jogadaPC.manobrabilidade:
            jogadorPC.pontos += 1
            print(f"{jogadorPC} ganhou a rodada!")
        else:
            print(f"{jogador1} e {jogadorPC} empataram!")
        
        return 'Curva'

    @staticmethod
    def confronto(jogador1, jogadorPC, jogada1, jogadaPC):
        jogador1.poder += jogada1
        jogadorPC.poder += jogadaPC
        if jogador1.poder > jogadorPC.poder:
            jogadorPC.pontos - 1
            print(f"{jogador1} ganhou a rodada!")

        elif jogador1.poder < jogadorPC.poder:
            jogador1.pontos - 1
            print(f"{jogadorPC} venceu a rodada!")

        else:
            print(f"{jogador1} e {jogadorPC} empataram!")

        return 'Confronto'

    @staticmethod
    def escolherpistas(jogador1, jogadorPC):
        jogada1, jogadaPC = estruturadado.Dado.jogadadedado(jogador1, jogadorPC)
        pistas = [ Pistas.Reta, Pistas.curva, Pistas.confronto]
        escolherpista = random.choice(pistas)
        return escolherpista

print(Pistas.escolherpistas)


    