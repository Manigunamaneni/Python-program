name = input("Enter student name: ")
roll_no = input("Enter roll number: ")

sub1 = int(input("Enter Subject 1 marks: "))
sub2 = int(input("Enter Subject 2 marks: "))
sub3 = int(input("Enter Subject 3 marks: "))
sub4 = int(input("Enter Subject 4 marks: "))
sub5 = int(input("Enter Subject 5 marks: "))

total = sub1 + sub2 + sub3 + sub4 + sub5
average = total / 5
percentage = (total / 500) * 100

if percentage >= 90:
    grade = "A"
elif percentage >= 75:
    grade = "B"
elif percentage >= 60:
    grade = "C"
elif percentage >= 40:
    grade = "D"
else:
    grade = "F"

if sub1 < 35 or sub2 < 35 or sub3 < 35 or sub4 < 35 or sub5 < 35:
    result = "Fail"
else:
    result = "Pass"

print("\n----- REPORT CARD -----")
print("Name:", name)
print("Roll No:", roll_no)
print("Total:", total)
print("Average:", average)
print("Percentage:", percentage)
print("Grade:", grade)
print("Result:", result)
