class complex:
    def __init__(self,r,i,z):
        self.r=r
        self.i=i
        self.z=z
    def __add__(self,c2):
        return complex(self.r+c2.r,self.i+c2.i,+self.z+c2.z) 
    def __mul__(self,c2):
        return self.r*c2.r + self.i*c2.i + self.z*c2.z
    def __str__(self):
        return f"{self.r}i,{self.i}j,{self.z}k"
        
c1=complex(1,2,4)
c2=complex(3,4,6)
print(c1+c2)       
print(c1*c2)