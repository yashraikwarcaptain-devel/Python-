from random import randint
class train():
    def __init__(self,trainno):
        self.trainno=trainno
    def book(self ,fro,to):
        print("ticket is booked in train ",self.trainno,"from",fro,"to",to)
    def getstatus(self):
        print("print",self.trainno,"is running on time ")
    def getfare(self,fro,to):
        print("ticket is booked in train ",self.trainno,"from",fro,"to",to,"is",randint(222,5555))
        
t=train(12961)
t.book("ratlam","ujn")
t.getstatus()
t.getfare("rtm","ujn")        