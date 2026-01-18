
#read file
f=open("dummy.txt","r")
content=f.read()
print(content)

#edit file
f=open("dummy.txt","w")
f.write("wrong text")
f.close()

f=open("dummy.txt","r")
con=f.read()
print(con)

#edit add an file tst
f=open("dummy.txt","a")
f.write("hi hello")

f=open("dummy.txt","r")
conn=f.read()
print(conn)