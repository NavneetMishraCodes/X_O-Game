import functions

# initialize the game matrix 
game_matrix = [["_" for _ in range(3)] for _ in range(3)]

# game variables
computer_move = "None"

# the main game loop 
for _ in range(5):
    print("Computer Move: ", computer_move)
    functions.print_game_matrix(game_matrix)
    x, y = input("Enter ',' separated cords of the move: ").split(",")
    game_matrix[x][y] = "X" # user plays move
    computer_move = functions.computer_move(game_matrix)
