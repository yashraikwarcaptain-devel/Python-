mylis=[1,2,3,4,5,6]
# squaredlis=[]
# for item in mylis:
#     squaredlis.append(item*item)
squaredlis=[i*i for i in mylis]
print(squaredlis)    


#OR

n=int(input("write a no. for table "))
table=[n*i for i in range(1,11)]
print(table)