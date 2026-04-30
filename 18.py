board = [" "]*9

def print_board():
    for i in range(0, 9, 3):
        print(board[i], "|", board[i+1], "|", board[i+2])

def play():
    player = "X"
    
    for turn in range(9):
        print_board()
        move = int(input(f"Player {player}, enter position (0-8): "))
        
        if board[move] == " ":
            board[move] = player
            player = "O" if player == "X" else "X"
        else:
            print("Invalid move")
    
    print_board()

play()