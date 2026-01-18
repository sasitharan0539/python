class passenger:
    name="enter the name="
    place="enter the place="
    age="enter the age="
    def party(self):
        print("happy party")
    def honey_moon(self):
        print("happy jorney")
    def study(selfs):
        print("study well")
suresh=passenger()
suresh.name="suresh"
suresh.place="ooty"
suresh.age="19"

ramesh=passenger()
ramesh.name="ramesh"
ramesh.place="kerala"
ramesh.age=22

vicky=passenger()
vicky.name="vicky"
vicky.age=18
vicky.place="coimbatore"

suresh.party()
ramesh.honey_moon()
vicky.study()

print(suresh.place)
print(ramesh.age)
print(vicky.name)

#example2

class student:
    def __init__(self):
        self.name=""
        self.age=''
        self.dept=""
    def student_detail(self):
        print("name",self.name)
        print("age",self.age)
        print("dept",self.dept)
stu_1=student()
stu_1.name="ravi"
stu_1.age=19
stu_1.dept="it"

stu_2=student()
stu_2.name="mani"
stu_2.age=20
stu_2.dept="cse"

stu_3=student()
stu_3.name="kavi"
stu_3.age=19
stu_3.dept="ece"

stu_1.student_detail()
stu_2.student_detail()
stu_3.student_detail()