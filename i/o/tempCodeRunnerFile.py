word="donkey"
with open("donkey.txt","r") as f:
    content =f.read()
conte= content.replace(word,"#"*len(word))
with open("donkey.txt","w") as f:
    f.write(conte)    
f.close()    