class complex:
    def __init__(self,l):
        self.l=l
    def __len__(self):
        return len(self.l)   
c1=complex(1,2,4)
print(len(c1))