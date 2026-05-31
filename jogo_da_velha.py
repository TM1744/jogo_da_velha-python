branco = " "

token = ["X", "O"] 

def criar_board():
    board = [
        [branco, branco, branco],
        [branco, branco, branco],
        [branco, branco, branco],
    ]

    return board

def print_board(board):
    for i in range(3):
        print("|".join(board[i]))

        if(i < 2):
            print('------')

def get_input_valido(mensagem):
    try:
        numero = int(input(mensagem))

        if (numero >= 1 and numero <= 3):
            return numero - 1
        else:
            print("Número precisa estar entre 1 e 3")
            return get_input_valido(mensagem)
    except:
        print("Número inválido")
        return get_input_valido(mensagem)

def verica_movimento(board, i, j):
    if (board[i][j] == branco):
        return True
    else:
        return False

def faz_movimento(board, i, j, jogador):
    board[i][j] = token[jogador]

def verifica_ganhador(board):
    for i in range(3):
        if (board[i][0] == board[i][1] and board[i][1] == board[i][2] and board[i][0] != branco):
            return board[i][0]
    
    for i in range(3):
        if (board[0][i] == board[1][i] and board[1][i] == board[2][i] and board[0][i] != branco):
            return board[0][i]
    
    if (board[0][0] != branco and board[0][0] == board[1][1] and board[1][1] == board[2][2]):
        return board[0][0]

    if (board[0][2] != branco and board[0][2] == board[1][1] and board[1][1] == board[2][0]):
        return board[0][2]

    for i in range(3):
        for j in range(3):
            if (board[i][j] == branco):
                return False
    
    return "EMPATE"

def get_posicoes(board):
    posicoes = []
    for i in range(3):
        for j in range(3):
            if (board[i][j] == branco):
                posicoes.append([i, j])
    return posicoes