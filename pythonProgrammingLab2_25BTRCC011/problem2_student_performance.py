print(" Student Grade Calculator")
print("-" * 35)

student_name = input("Student Name: ")
usn = input("USN / Roll No: ")

marks = []
total_marks = 0

print("\nEnter marks out of 100:")
for i in range(1, 6):
    score = float(input(f"  Subject {i}: "))
    marks.append(score)
    total_marks += score

percentage = total_marks / 5

if percentage >= 90:
    grade = "O (Outstanding)"
elif percentage >= 80:
    grade = "A+"
elif percentage >= 70:
    grade = "A"
elif percentage >= 60:
    grade = "B"
elif percentage >= 50:
    grade = "C"
else:
    grade = "RA (Re-appear)"

print("\n" + "=" * 40)
print(f"       REPORT CARD: {student_name.upper()}")
print(f"       USN: {usn}")
print("=" * 40)

for i, score in enumerate(marks, start=1):
    print(f"Subject {i}: {score:>22.2f} / 100")

print("-" * 40)
print(f"{'Total Marks:':<18} {total_marks:>12.2f} / 500")
print(f"{'Percentage:':<18} {percentage:>12.2f}%")
print(f"{'Final Grade:':<18} {grade:>13}")
print("=" * 40)