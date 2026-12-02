filepathlp="C:\\muz\\1st semester\\GCS-182\\PROJECT\\" #file path if program is running on home pc
filepathpc="D:\\1st semester\\GCS-182\\PROJECT\\" #file path if program is running on laptop
mainfp=filepathlp
def createfile():
    f=open(mainfp+"users.txt","a") #make sures old file is already there or makes one if there is no file 
    f.close()
def displayrecord(name):
    with open(mainfp+"users.txt","r") as f:
        lines=f.readlines() #reads the all the current lines and stores them in a list
    for line in lines: #loops with every line 
        if line.startswith("Name:"+name): #check if required line to display is found
            print(line) #print the line
            break #leave loop after line found           
def findrecord(name):
    with open(mainfp+"users.txt","r+") as f:
        if f.read().find("Name:"+name)==-1: #check if name not in record
            f.write(f"Name:{name}-Wins:0-Losses:0-Draws:0\n")
            print("Welcome to the game",name) #adds new name to file and welcomes new player
        else:
            print("Welcome back "+name+", here are your past stats:") #greets returning player
            displayrecord(name) #print"s users old stats
def update(name,result):
    with open(mainfp+"users.txt","r") as f:
        lines=f.readlines() #reads the all the current lines and stores them in a list
    for linenum in range(len(lines)): #loops with every line index
        if lines[linenum].startswith("Name:"+name): #check if required line to be changed is found
            nline=lines[linenum] #stores the line to nline to update it
            break #leave loop after line found 
    match result.upper():
        case "W": #if player won
            si=nline.find("Wins:")+5
            ei=nline.find("-Losses:")
        case "L": #if player lost
                si=nline.find("Losses:")+7
                ei=nline.find("-Draws:")
        case "D": #if game was a draw
                si=nline.find("-Draws:")+7
                ei=-1
    num=int(nline[si:ei])+1 #si and ei stores the starting and ending locations of the required number, num stores the new number to be added
    nline=nline[:si]+str(num)+nline[ei:] #num replaces the old number while leaving other characters in the line unchanged
    lines[linenum]=nline #replaces the old line with the modified line in the list
    with open(mainfp+"users.txt","w") as f:
         f.writelines(lines) #replaces all old lines in file to add the lines back with the updated line        
