a=[]
print("enter the 10 numbers")
for i in range (10):
    b=int(input("enter the number"+str(i+1)+"="))
    a.append(b)
print(a)

num=0
for i in a:
    num=num+i
print(num)