#constructor
class student:
    def __init__(self):
        pass
    def __init__(self, name, age,branch):
        self.name=name
        self.age=age
        self.branch=branch
y1=student("yrr",21,"ai&civil")
print(y1.name,y1.age,y1.branch)

#constructor and object class
class stud:
    colle="\nPITS\n"
    def __init__(self):
        pass
    def __init__(self, name, mark,m,e,h):
            self.name=name
            self.mark=mark
            self.m=m
            self.e=e
            self.h=h
    def show(self):
        print("the name is ",self.name,"marks is ",self.mark,"marks of e ",self.e,"marks of m ",self.m,"marks of h ",self.h)
        per=(self.m+self.e+self.h)/3            
        print(per)
s1=stud("yrr",88,67,56,77)
s1.show()
print(s1.colle)        

#constructor through
class car:
    def __init__(self):
         self.acc=False
         self.brea=False
         self.clas=False
    def start(self):
        self.due=True
        self.acc=True
    print("car works ")    
c=car()
c.start()

#multiple inheritance with constructor
class employee:
    def __init__(self,name,id):
        self.n=name
        self.id=id
    def showdetails(self):
        print("the name is ",self.n,"Id is ",self.id)
        
        
class program():
    def __init__(self,address):
        self.a=address
    def show(self):
        print(self.a)
class info(program,employee):
    def __init__(self, name,id,address,call):
        employee.__init__(self,name,id)
        program.__init__(self,address)
        self.m=call
    def show(self):
        print("employee ",self.n," id ",self.id," address  ",self.address," call ",self.m)
f=info("yash ",2004,"mumbai",7067147214)
f.showdetails()