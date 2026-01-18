class phone():
    chargertype="ctype"
    def __init__(self,brand,price):
        self.brand=brand
        self.price=price
   
    def display(self):
        print("brand:",self.brand)
        print("price:",self.price)
        print("chargertype",self.chargertype)
phone.chargertype="btype"
samsung=phone("samsung","10000")
samsung.display()

redmi=phone("redmi","20000")
redmi.display()