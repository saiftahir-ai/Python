# ------------------------------------------
# 1. Basic Continue Statement
# ------------------------------------------

print("BASIC CONTINUE STATEMENT")

for number in range(1, 6):

    if number == 3:
        continue

    print(number)

print()


# ------------------------------------------
# 2. Continue with a For Loop
# ------------------------------------------

print("CONTINUE WITH FOR LOOP")

for number in range(1, 11):

    if number == 5:
        continue

    print(number)

print()


# ------------------------------------------
# 3. Skip Even Numbers
# ------------------------------------------

print("SKIP EVEN NUMBERS")

for number in range(1, 11):

    if number % 2 == 0:
        continue

    print(number)

print()


# ------------------------------------------
# 4. Skip Odd Numbers
# ------------------------------------------

print("SKIP ODD NUMBERS")

for number in range(1, 11):

    if number % 2 != 0:
        continue

    print(number)

print()


# ------------------------------------------
# 5. Continue with a List
# ------------------------------------------

print("CONTINUE WITH LIST")

students = ["Saif", "Ali", "Ahmed", "Usman", "Hamza"]

for student in students:

    if student == "Ahmed":
        continue

    print(student)

print()


# ------------------------------------------
# 6. Continue with a While Loop
# ------------------------------------------

print("CONTINUE WITH WHILE LOOP")

number = 0

while number < 10:

    number += 1

    if number == 5:
        continue

    print(number)

print()


# ------------------------------------------
# 7. Skip Negative Numbers
# ------------------------------------------

print("SKIP NEGATIVE NUMBERS")

numbers = [10, -5, 20, -10, 30, -15, 40]

for number in numbers:

    if number < 0:
        continue

    print(number)

print()


# ------------------------------------------
# 8. Skip Empty Names
# ------------------------------------------

print("SKIP EMPTY NAMES")

names = ["Saif", "", "Ali", "Ahmed", "", "Usman"]

for name in names:

    if name == "":
        continue

    print(name)

print()


# ------------------------------------------
# 9. Display Xenoriq Labs Services
# ------------------------------------------

print("XENORIQ LABS SERVICES")

services = [
    "Web Development",
    "",
    "Full Stack Development",
    "AI and Machine Learning",
    "",
    "Flutter App Development"
]

for service in services:

    if service == "":
        continue

    print("Our Service:", service)

print()


# ------------------------------------------
# 10. Skip Failed Student Marks
# ------------------------------------------

print("STUDENT MARKS")

marks = [85, 0, 90, 45, 0, 78, 92]

for mark in marks:

    if mark == 0:
        continue

    print("Student Marks:", mark)

print()