a=int(input("write a no. "))
b=int(input("write a no. "))
if b==0:
    raise ZeroDivisionError("we can't divide by zero budddy")
else:
    print("the division a/b is ",a/b)