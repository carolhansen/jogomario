import corredores
import estruturapersonagem
import random

class Dado:
    @staticmethod
    def jogardado():
        resultado = random.randint(1, 6)
        return resultado

    @staticmethod
    def jogadadedado(jogador1, jogadorPC):
        jogada1 = Dado.jogardado()
        jogadaPC = Dado.jogardado()

        print(f" O {jogador1} tirou {jogada1} no dado!")
        print(f"O {jogadorPC} tirou {jogadaPC} no dado!")
        return jogada1, jogadaPC

