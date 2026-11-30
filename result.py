name = input("Enter name: ")
marks = []

for i in range(5):
    m = int(input("Enter marks: "))
    marks.append(m)

total = sum(marks)
percentage = total / 5

if all(m >= 35 for m in marks):
    result = "PASS"
else:
    result = "FAIL"

print("Name:", name)
print("Total:", total)
print("Percentage:", percentage)
print("Result:", result)