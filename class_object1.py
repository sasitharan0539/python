class laptop:
   
    def __init__(self):
         self.price=0
         self.ram=""
         self.proccesor=""
        
    def display (self):
        print("display")
        print("ram",self.ram)
        print("price",self.price)
        print("process",self.proccesor)
hp=laptop()

hp.price=100000
hp.ram="16gb"
hp.proccesor="i7"
hp.display()
