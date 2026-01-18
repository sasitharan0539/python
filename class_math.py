class laptop():
    chargertype="ctype"
    def __init__(self):
        self.brand=""
        self.price=34
    def setprice(self,price):
        self.price=price
    def getprice(self):
        print(self.price)
    def changechargertype(cls):
        cls.chargertype="btype"
        print("chargertype")
hp=laptop()
hp.getprice()
hp.changechargertype()