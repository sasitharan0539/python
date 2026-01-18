class fruit:
    def __init__(self,col):
        self.color=col
apple=fruit("red")
print(apple.color)

#example2

class teacher:
    def __init__(self,name,reg):
        self.name=name
        self.reg_no=reg
    def detail(self):
        print("name",self.name)
        print("reg",self.reg_no)
t1=teacher("kala","43")
t2=teacher("mala","56")
t1.detail()
t2.detail()

#example3
class caluclator:
    def __init__(self,f1,f2):
        self.f1=f1
        self.f2=f2
    def add(self):
        print("addition=",self.f1+self.f2)
    def sub(self):
        print("subraction=",self.f1-self.f2)
    def div(self):
        print("division=",self.f1/self.f2)
    def mul(self):
        print("multiplication=",self.f1*self.f2)
a=int(input("enter the a value="))
b=int(input("emter the b value="))
obj1=caluclator(a,b)
obj1.add()
obj1.sub()
obj1.mul()
obj1.div()