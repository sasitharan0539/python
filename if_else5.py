english=int(input("enter the english mark"))
tamil=int(input("enter the tamil mark"))
cse=int(input("enter the cse mark"))
python=int(input("enter the python mark"))
physics=int(input("enter the physics mark"))
total_mark=english+tamil+cse+python+physics
avg_mark=total_mark/5
if(avg_mark>=35):
    print("u are not required special class")
else:
    print("u have an special class")