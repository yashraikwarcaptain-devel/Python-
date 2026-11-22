f=open("i\\o/poem.txt")
content=f.read()
if("the" in content):
    print("it is pressent what u are searching ")
else:
    print("what u are searching is not here")
f.close()

#OR


with open("i\\o/poem.txt") as f:
    lines = f.readlines()

lineno=1
for line in lines:
    if("the" in content):
        print("it is pressent what u are searching on line no. ",lineno)
        break
    lineno+=1   
else:
    print("what u are searching is not here")
f.close()

