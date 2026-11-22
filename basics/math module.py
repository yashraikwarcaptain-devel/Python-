import math
def gcd(a,b):
    while b:
        a,b=b,a%b
    return a
a=78
b=20
result=gcd(a,b)
print("the gcd no. is ",result)    

square=math.sqrt(10)
print("the square root is ",square)

def greet(name,message="hello"):
    print(message,name)
greet("yash ray")
greet("sarthak","hello bhai")    

power=pow(2,3)
print("2 to the power 3 is ",power)

def newton(n,temp=0.01):
    if n<0:
        print("we can't find the square negative no.  ")
    x=float(n)
    while n:
        formula=0.5*(x+(n/x))
        if(x-formula)<temp:
            return formula
        x=formula   
n=int(input("write a no. "))
result=newton(n)
print("the no. is ",n)
print("the squarroot is ",result)                 

def expo(a,b):
    result=a**b
    return result
a=5
b=4
output=expo(a,b)
print(a,"raised to the power of ",b,"is: ",output)