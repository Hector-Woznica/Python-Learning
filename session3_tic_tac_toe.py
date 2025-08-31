board = ["_","_","_","_","_","_","_","_","_"]
print(board[0:3])
print(board[3:6])
print(board[6:9])

player = 1
for i in range(9):
    index = int(input(f"player {player}: 0 to 8:"))
        
    if player==1:
        board[index] = "X"
        
    elif player ==-1:
        board[index] = "O"

    print(board[0:3])
    print(board[3:6])
    print(board[6:9])
    if board[0] == board[1]==board[2] and board[0] !="_":
        print("winner",board[0],"player",player)
        break
    if board[0] == board[3]==board[6] and board[0] !="_":
        print("winner",board[0],"player",player)
        break
    if board[0] == board[4]==board[8] and board[0] !="_":
        print("winner",board[0],"player",player)
        break
    if board[1] == board[4]==board[7] and board[1] !="_":
        print("winner",board[1],"player",player)
        break
    if board[2] == board[5]==board[8] and board[2] !="_":
        print("winner",board[2],"player",player)
        break
    if board[3] == board[4]==board[5] and board[3] !="_":
        print("winner",board[3],"player",player)
        break
    if board[6] == board[7]==board[8] and board[6] !="_":
        print("winner",board[6],"player",player)
        break
    if board[0] == board[3]==board[6] and board[0] !="_":
        print("winner",board[0],"player",player)
        break
    player = player * -1


print("GAME OVER")