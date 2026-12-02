import user_data #import user data to use its functions for file management
import proj02a #import proj02a to use its functions for running the game
user_data.createfile() 
namelist=[] #a list to store names
for i in range(2): #run loop to store names
    namelist.append(input(f"Player {i+1}, please enter your name: "))
    user_data.findrecord(namelist[i]) #checks if name is there using the function from user data
while True: #keeps running loop until user enters valid symbol
    symbol=input(namelist[0]+", choose a symbol either X or O: ") #asks user for symbol
    match symbol:
        case "X":
            symdict={namelist[0]:"X",namelist[1]:"O"} # X is given to player 1, O is given to player 2          
            break
        case "O":
            symdict={namelist[0]:"O",namelist[1]:"X"} # O is given to player 1, X is given to player 2     
            break
        case _: #otherwise
            print("Invalid symbol!") #gives error      
again="Y" #run game first time
while again=="Y": #keep running game until users want to stop
    print("THE GAME BEGINS!")
    resdict=proj02a.play(symdict,namelist) #runs game using play function from proj02a which also returns result dict
    user_data.update(namelist[0],resdict[namelist[0]])
    user_data.update(namelist[1],resdict[namelist[1]]) #updates stats of players using result dict
    if resdict[namelist[0]]=="D":
        print("It's a draw! Game Over!") #if no one won
    else:
        for i in range(2): #runs loop to see who won
            if resdict[namelist[i]]=="W":
                wi=i #index of player who won
            else:
                li=i #index of player who lost
        print(namelist[wi]+" won! "+namelist[li]+" lost!") #respectively prints who won and who lost        
    print()
    again=input("Play again (y/n)? :").upper() #ask if users want to play again
    print()    
for name in namelist:
    if input(name+", do you want to see your new stats (y/n)? : ").upper()=="Y": 
        user_data.displayrecord(name) #after asks each player if they want to see their stats

