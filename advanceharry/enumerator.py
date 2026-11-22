l=[3,232,2321,4223]

# index = 0
# for item in l:
#     index +=1
#     print("the item no. ",index,"is",item)
    
for index,item in enumerate(l):
    print("the item no. ",index,"is",item)
           
           
mine=[1,2,3,4,14,51,15,35,64]           
for i,item in enumerate(mine):
    if i==2 or i==4 or i==6:
        print(item)