import random
#creata an empty board
board = [" " for _ in range(9)]
def print_board():
    print()
    print(board[0], "|", board[1], "|", board[2])
    print("--/---/--/")
    print(board[3], "|", board[4], "|", board[5])
    print("--/---/--")
    print(board[6], "|", board[7], "|", board[8])
    print("--/---/--")
    print()
 #function - winning combinations
def check_winner(player):
    win_positions = [
        [0,1,2], [3,4,5], [6,7,8],
        [0,3,6], [1,4,7], [2,5,8],
        [0,4,8], [2,4,6]
    ] 
    #check if the player has all the 3 combinations
    for pos in win_positions:
        if board[pos[0]] == board[pos[1]] == board[pos[2]] ==player:
            return True
    return False
#function to check if the board is full
def is_full():
    return " " not in board     
print("You are P , AI is Q")
print("positions are 1 to 9")
#initialize the game
while True:
    print_board()
    #player move
    move = int(input("Enter position (1-9):")) -1 #position is in the correct index
    if board[move] ==" ": #check if the position is blank
        board[move] = "P"
    else:
        print("spot taken! Try again.")
        continue   #ask the user enter another position 
    if check_winner("P"):
        print_board()
        print("You win! 🎉🎉")
        break
    if is_full():
        print_board()
        print("It's a draw! 🤨")  
        break
    ai_move = random.choice([i for i in range(9) if board[i] == " "])
    board[ai_move] = "Q"
    print("AI chose position", ai_move + 1)
    if check_winner("Q"):
        print_board()
        print("AI wins!")
        break
    if is_full():
        print_board()
        print("It's a draw!")