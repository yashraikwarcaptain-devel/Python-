class calculator:
    def sqr(a):
        sqrt=a*a
        print("the sqrt is ",sqrt)
    def cubes(b):
        cube=b*b*b 
        print("the cube is ",cube)
    def root(x,n=2):
        root=x**(1/n)
        print("root is ",root)
cal=calculator
cal.sqr(4)
cal.cubes(3)               
cal.root(12,2)