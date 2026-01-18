
try:
    a= int (input("enter the number"))
    b=int(input("enter the number"))
    print(a+b)
    #method 1
except Exception :
    print("something")
    #method 2
except Exception as e:# all error using exception
    print("something",e)

#example
try:
    c=int(input("enter="))
    d=int(input("enter"))
    e=input()
    print(e/c)
    print(d)#not allocated d variable
except ValueError as e:#only use in value error
    print ("value error",e)
except TypeError as e:# use for type error
    print("type error",e)
except NameError as e:# name error
    print("name error",e)
finally:
    print("done")