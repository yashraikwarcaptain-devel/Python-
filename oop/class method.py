class employe:
    a=1
    def show(self):
        print("the class value of a is  ",self.a)
e=employe()
e.a=45 
e.show()       

#OR

class employee:
    a=1
    @classmethod
    def show(cls):
        print("the class value of a is  ",cls.a)
e=employee()
e.a=45 
e.show()       