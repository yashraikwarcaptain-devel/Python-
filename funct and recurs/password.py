import random
chars="abcdefghijklmnopqrstuvwxyz0123456789QWERTYUIOPALSKDJFGHZMXNCBV()$@#!&*"
length=int(input("enter lengths "))
password=""
for a in range(length):
    password==random.choice(chars)
print(password)    