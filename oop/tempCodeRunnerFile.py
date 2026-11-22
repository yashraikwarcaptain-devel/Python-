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