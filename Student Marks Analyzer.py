subjects = ["Python", "Java", "SQL", "Data Science", "Maths"]
marks=[59,34,48,35,98]
for subject,mark in zip(subjects,marks):
    if mark<35:
        print(subject,":",mark ,"-","Fail")
    elif mark>=35 and mark<60:
        print(subject, ":", mark, "-", "Pass","-","Grade C")
    elif mark>=60 and mark<75:
        print(subject, ":", mark, "-", "Pass", "-", "Grade B")
    elif mark>=75 and mark<90:
        print(subject, ":", mark, "-", "Pass", "-", "Grade A")
    elif mark>=90 and mark<=100:
        print(subject, ":", mark, "-", "Pass", "-", "Grade A+")
    else:
        print(subject,":",mark,"-","Pass")
total=sum(marks)
print("Marks",marks)
print("Total Marks :",total)
count=len(marks)
avg=total/count
print("Average:",avg)
print("Highest number:",max(marks))
print("Lowest number:",min(marks))
