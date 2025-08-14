class Corredores:
    def __init__(self, nome, velocidade, poder, manobrabilidade, pontos):
        self.nome = nome
        self.velocidade = velocidade
        self.poder = poder
        self.manobrabilidade = manobrabilidade
        self.pontos = 0
    
    def get_info(self):
        print(f"O nome do jogador escolhido é {self.nome}, sua velocidade é {self.velocidade}, o poder é {self.poder} e a manobrabilidade {self.manobrabilidade}")

    def __str__(self):
        return self.nome



