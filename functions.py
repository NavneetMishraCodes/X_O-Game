import random

def print_game_matrix(matrix):
    print("----------")
    for row in matrix:
        print(" | ".join(row))
        print("----------")

def computer_move(matrix):
    available_moves = []
    for i in range(3):
        for j in range(3):
            if matrix[i][j] == "_":
                available_moves.append([i,j])
    x, y = random.choice(available_moves) # computer selecting move
    matrix[x][y] = "O" # computer plays move
    return [x,y]

def check_win(matrix, player):
    # checking along diagonals using non-loop constant operations
    if matrix[0][0] == player and matrix[1][1] == player and matrix[2][2] == player:
        return True
    if matrix[0][2] == player and matrix[1][1] == player and matrix[2][0] == player:
        return True
    
    # checking along rows
    for row in matrix:
        if row[0] == player and row[1] == player and row[2] == player:
            return True

    # checking along columns
    for col_index in range(3):
        for row_index in range(3):
            if matrix[row_index][col_index] != player:
                break
        else:
            return True
