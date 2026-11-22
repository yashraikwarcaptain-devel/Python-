class employ:
    salary=234
    increment=20
    @property
    def salaryafterincr(self):
        return(self.salary+self.salary*(self.increment/100))
    @salaryafterincr.setter
    def salaryafterincr(self,salary):
        self.increment=((salary/self.salary)-1)*100

e=employ()
e.salaryafterincr=300
print(e.salaryafterincr)