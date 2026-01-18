a=[1,2,3,4,5]
print("append operation")
b=int(input("enter the number"))
a.append (b)
print(a)
print("show specific position in list")
print(a[1])
print("insert operation")
a.insert(4,6)
print(a)
print("modify the particulart data")
a[0]=11
print(a)
print("remove the data in list")
a.pop(5)
print(a)
print("add the two list")
b=[6,7,8,90]
a.extend(b)
print(a)
#tuple has no modifiable
k=(1,2,3,45)
print(k)
o=list[k]
print(k)
#set is not contain duplicate values
set={1,2,3,4,5,5}
print(set)

#dictionary
student_detail={"name":"aaa",
                "age":19,"dept":"it"}
print(student_detail)
print("dictionary keys")
print(student_detail.keys())
print("dictionary values")
print(student_detail.values())
print(student_detail ["dept"])
print("add the key  value pait")
student_detail["cgpa"]=9
print(student_detail)
print("remove option in dictionary")
student_detail.pop("age")
print(student_detail)
print("remove dictionary")
student_detail.clear()
print(student_detail)
