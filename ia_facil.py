import random
from jogo_da_velha import get_posicoes

def movimentoIA_facil(board):
    possibilidades = get_posicoes(board)
    
    if not possibilidades:
        return None, None
        
    melhor_movimento = random.choice(possibilidades)
    
    return melhor_movimento[0], melhor_movimento[1]