def sum(n):
    if(n==1):
        return 1
    return sum(n-1)+n
print(sum(4))

#OR

def convert(n):
    cm=n*2.54
    print(cm)
convert(5)

def rem(l,word):
    n=[]
    for item in l:
        if not(item ==word):
            n.append(item.strip(word))
    return n
l=["yash","ray","raikwar"] 
print(rem(l,"a"))   

#OR

def table(n):
    for i in range(11):
        print(n*i)
table(4)   