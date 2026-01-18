mark=int(input("enter the mark"))
if(mark<=35):
    print("poor student")
elif(mark>35)and(mark<=70):
    print("average student")
elif(mark>70)and(mark<100):
    print("excellent student")
else:
    print("the mark is out of range")

#mini calci
a=int(input("enter the a value="))
b=int(input("enter the b value="))
opp=str(input("choose the operation is add/sub/mul/div"))
if(opp=="add"):
    print("the addition of a,b is",a+b)
elif(opp=="sub"):
    print("subtraction of a,b is ",a-b)
elif(opp=="div"):
    print("the division of a,b is",a/b)
elif(opp=="mul"):
    print("the multiplication of a,b is",a*b)
else:
    print("the given opp is only add,mul,div,sub")

#player scholar

score_percentage=int(input("enter the score"))
if(score_percentage>=70):
    name=str(input("enter the player name"))
    department=str(input("enter the department"))
    location=str(input("enter the location"))
    print("ur eligible")
    print(name)
    print(department)
    print(location)
    print("scholarship is applied")
else:
    print("ur not eligible")
  

