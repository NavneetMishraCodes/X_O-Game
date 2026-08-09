import random

def print_game_matrix(matrix):
    print("-------------------")
    for row in matrix:
        print(" | ".join(row))
        print("-------------------")

def computer_move(matrix):
    available_moves = []
    for i in range(3):
        for j in range(3):
            if matrix[i][j] == "_":
                available_moves.append([i,j])
    x, y = random.choice(available_moves) # computer selecting move
    matrix[x][y] = "O" # computer plays move
    return [x,y]
