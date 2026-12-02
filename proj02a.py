def checkboard(b): #checks if winning condition is completed 
    for c in range(3): 
        if b[0][c]==b[1][c] and b[1][c]==b[2][c] and b[1][c]!=" ":
            return True
    for r in range(3):
        if b[r][0]==b[r][1] and b[r][1]==b[r][2] and b[r][1]!=" ":
            return True    
    if b[0][0]==b[1][1] and b[1][1]==b[2][2] and b[1][1]!=" ":
        return True
    if b[0][2]==b[1][1] and b[1][1]==b[2][0] and b[1][1]!=" ":
        return True
    return False
def display(b): #displays the current values on the board
    print("  "+b[0][0]+"  |  "+b[0][1]+"  |  "+b[0][2]+"  ")
    print("-"*17)
    print("  "+b[1][0]+"  |  "+b[1][1]+"  |  "+b[1][2]+"  ")
    print("-"*17)
    print("  "+b[2][0]+"  |  "+b[2][1]+"  |  "+b[2][2]+"  ")
def play(symdict,namelist): #plays the game, symdict shows which symbol belongs to whom
    names=namelist.copy() #name are in a list to keep changing turns
    board=[[" "," "," "], #initilise empty board
           [" "," "," "],
           [" "," "," "]]
    resdict={names[0]:"D",names[1]:"D"} #initilise current result of the game
    moves=0
    display(board) #displayes empty board
    done=False #condition to leave loop if somone won
    while moves<9 and not done: #if all slots aren't full and no one has won yet
        cur=names[0] #player's name who is currently playing is stored
        notcur=names[1] #player's name who is currently NOT playing is stored
        print(cur+"'s turn:")
        while True: #keeps looping until user picks a valid position
            try:
                r=int(input("Enter row: "))-1
                if r>=0 and r<=2: #if row is valid
                    c=int(input("Enter column: "))-1
                    if c>=0 and c<=2: #if column is valid
                        if board[r][c]==" ": #if slot is empty
                            board[r][c]=symdict[cur] #stores the symbol belonging to current player
                            if moves>=3 and checkboard(board): #check if the player won
                                resdict[cur]="W" #current player won
                                resdict[notcur]="L" #other player lost
                                done=True #someone won, outer loop will end
                            else:
                                moves+=1 
                                names.reverse() #swaps postion of names to pick other player for next turn
                            break    
                        else:
                            print("Position already taken!")
                    else:
                        print("Invalid column number!")
                else:
                    print("Invalid row number!")
            except ValueError: #ensures user only enters a number
                print("Enter only number!")        
        display(board) #displayes board after user picked valid position       
    return resdict #returns result of each player                                   

