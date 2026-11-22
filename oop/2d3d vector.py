class twod:
    def __init__(self,i,j):
        self.i=i
        self.j=j
    def show(self):
        print("the vector is ",self.i,"i + ",self.j,"j ")    
class threed(twod):
    def __init__(self,i,j,k):
        super().__init__(i,j)
        self.k=k 
    def show(self):
        print("the vector is ",self.i,"i + ",self.j,"j + ",self.k,"k ")    
a=twod(1,2)
a.show()
b=threed(1,2,3)
b.show()