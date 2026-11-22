class employee:
    a=1
    @classmethod
    def show(cls):
        print("the class value of a is  ",cls.a)
    @property
    def name(self):
        return f"{self.name} {self.lname}"        
    @name.setter
    def name(self,value):
            self.fname=value.split(" ")[0]
            self.lname=value.split(" ")[2]
e=employee()
e.a=45 
e.name="yash ray raikwar"
print(e.fname,e.lname)
e.show()       