b=int(input("enter the age="))
a=int(input("enter the salary"))
if(a>=20000 or b<=25):
    print("you are eligible to get load")
    loan_amount=int(input("enter the loan amount"))
    if(loan_amount<=50000):
        print("you are under an load amount")
    else:
         print("the loan amount is greater so it is not acceptable")
else:
    print("you are not eligible")


#example

