import random
from minimax import movimento_ia
from ia_facil import movimentoIA_facil

def movimentoIA_medio(board, jogador):
    chance = random.random()
    
    if chance < 0.5:
        print("IA Média decidiu pensar (Minimax)!")
        return movimento_ia(board, jogador)
    else:
        print("IA Média se distraiu (Jogada Aleatória)!")
        return movimentoIA_facil(board)