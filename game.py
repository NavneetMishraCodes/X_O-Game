import functions

# introduce and start the game
print("Welcome to the X-O Game!")
print("You: X | Computer: O")
print("Let's Play!")
print()

# initialize the game matrix 
game_matrix = [["_" for _ in range(3)] for _ in range(3)]

# game variables
computer_move = "None"

# the main game loop 
for _ in range(5):
    print("Computer Move: ", computer_move)
    functions.print_game_matrix(game_matrix)
    x, y = input("Enter ',' separated cords of the move: ").split(",")
    x = int(x)
    y = int(y)
    game_matrix[x][y] = "X" # user plays move

    # game check

    computer_move = functions.computer_move(game_matrix) # computer plays move
