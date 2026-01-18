def painter(msg): 
    print(msg,"paint")
painter("i am")
#sample return program
def value():
    return 10
a=value()
print(a)

#autentication

s_username="emc"
s_password=123

uname=str(input("enter the username="))
passs=str(input("enter password="))
def validate():
    if(s_username==uname) and (s_password==passs):
             return True
    else:
             return False
a=validate()
print(a)

#multiplication funtion
def add(a1,a2):
      return a+b
a=int(input("enter the value="))
b=int(input("enter the value="))
c=int(input("enter the value"))
added=add(a,b)
output=added*c
print(output)
        