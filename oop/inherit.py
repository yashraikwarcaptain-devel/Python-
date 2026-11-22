class employe:
    company="Google"
    def show(self):
        print("the name is ",self.company)

# class program:
#     company="ITC"
#     def show(self):   
#         print("the name is ",self.name,"the salary is ",self.salary)
class coder:
    language="python"
    def printlan(self):
        print("the language is ",self.language)
    
class programmer(employe,coder):
    company="Micorsoft"
    def shownam(self):
        print("the company  is ",self.company)
a=employe()
b=programmer()      
b.show()
b.printlan()
b.shownam()

#single inheritance with constructor

class employe:
    def __init__(self,name,id):
        self.name=name
        self.id=id
    def showdetail(self):
        print("the employee name  ",self.name,"the id is ",self.id)
class program(employe):
    def show(self):
        print("default index ")
e1=employe("a to y ",17818)
e1.showdetail()
e2=program("me_&_you ",2004)
e2.showdetail()
e2.show()

#single inheritance with constructor 
class manager:
    def Manage(self):
        print("the person is manager ")
class employee(manager):
    def employee(self):
        print("the person is employee ")
emp=employee()
emp.Manage()
emp.employee()

#hybrid

class a:
    def __init__(self,name):
        self.name=name
    def show(self):
        print("the name is ",self.name)
class b(a):
    def __init__(self,name,color):
        super().__init__(name)
        self.color=color 
    def showa(self):
        print("the name is ",self.name,"the color is ",self.color)
class c(b):
    def __init__(self,name,color,num):
        super().__init__(name,color)
        self.num=num 
    def showb(self):
        print("the name is ",self.num)
class d(c):
    def __init__(self,name,color,num,where):
        super().__init__(name,color,num)
        self.where=where 
    def showc(self):
        print("the where is  ",self.where)
d1=d("a&u","black",22,"LA")
d1.show()
d1.showa()
d1.showb()
d1.showc()                   