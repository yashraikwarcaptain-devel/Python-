import random
given=random.randint(1,100)
enter=-1
while(enter != given):
    enter=int(input("enter a no. to guessing the right  "))
    if(given < enter):
        print("please try a smaller no. from guessed number   ")    
    elif(given >enter):
        print("please try to larger no. from guessed number  ")
    else:
        print("congrat u guessed the right no. which is  ",given )    