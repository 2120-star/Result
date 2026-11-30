name=input("Enter name:")
Course=input("Enter course:")
Marks=[]

for i in range(5):
    m=int(input("Enter marks:"))
    Marks.append(m)
total=sum(Marks)
percentage=total/5
if all(m>=35 for m in Marks):
    result="PASS"
else:
    result="FAIL"
print("Name:",name)
print("Course:",Course) 
print("Total marks:", total)
print("Percentage:", percentage)
print("result:",result)