player2=int(input("enter another player no. (1,0,-1) ::  "))
youstr=int(input("enter your choice from (1,0,-1) ::     "))
youdict={0:"r",1:"P",-1:"s"}

if youstr not in youdict:
    print("choose right given option   ")
else:
    you=youdict[youstr]
    if( player2 ==youstr):
        print("it is draw huh maybe we will see next time  ")
    elif(player2==-1 and you==1) or (player2==1 and you==0) or (player2==0 and you==-1):
        print("you win player 1 won ")
    
    else:
        print("you lose dude player 2 won ")    