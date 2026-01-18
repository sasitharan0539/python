class goa:
    name="enter the name"
    drink="drink yes or no "
    def party(self):
        print("lets party")
    def beach(self):
        print("swimming")
ramesh= goa()
suresh= goa()


print(ramesh.name)
ramesh.name="ramesh"

print(ramesh.name)
print(suresh.name)
suresh.name="suresh"
print(suresh.name)

print(ramesh.drink)
ramesh.drink="yeah"
print(ramesh.drink)

print(suresh.drink)
suresh.drink="nooo"
print(suresh.drink)

ramesh.party()
suresh.beach()

#laptop shop 
class laptop:
    price="enter the price"
    proccesser="enter the proccesser"
    ram="enter the ram"
hp=laptop()
dell=laptop()
lenova=laptop()

hp.price=100000
hp.proccesser="i7"
hp.ram="16gb"


dell.price=90000
dell.proccesser="amd7"
dell.ram="32gb"


lenova.price=60000
lenova.proccesser="i5"
lenova.ram="16gb"

print(hp.price)
print(dell.ram)
print(lenova.proccesser)
    