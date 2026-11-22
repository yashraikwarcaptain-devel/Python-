import random
def game():
    print("you are playing the game  ")
    score = random.randint(1, 100)
    with open("hiscore.txt","a+") as f:
        f.seek(0)
        content=f.read().strip()
        hiscore = f.read()
        if hiscore != "":
            hiscore = int(content)
        else:
            hiscore = 0
    print("hiscore  ",hiscore)
    print("your score  ", score)
    if score > hiscore:
        with open("hiscore.txt", "w") as f:
            f.write(str(score))
    return score
game()