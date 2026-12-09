
# ==========================================
# Python For Loop
# File: 30-python-for-loop.py
# Company: Xenoriq Labs
# ==========================================


# ------------------------------------------
# 1. Basic For Loop
# ------------------------------------------

print("BASIC FOR LOOP")

for i in range(5):
    print("Hello, Xenoriq Labs!")

print()


# ------------------------------------------
# 2. For Loop with Numbers
# ------------------------------------------

print("PRINT NUMBERS FROM 1 TO 10")

for number in range(1, 11):
    print(number)

print()


# ------------------------------------------
# 3. String as an Iterable
# ------------------------------------------

print("STRING ITERATION")

company = "Xenoriq Labs"

for character in company:
    print(character)

print()


# ------------------------------------------
# 4. List as an Iterable
# ------------------------------------------

print("LIST ITERATION")

students = ["Saif", "Ali", "Ahmed", "Usman"]

for student in students:
    print(student)

print()


# ------------------------------------------
# 5. Tuple as an Iterable
# ------------------------------------------

print("TUPLE ITERATION")

languages = ("Python", "JavaScript", "C++", "Java")

for language in languages:
    print(language)

print()


# ------------------------------------------
# 6. Dictionary as an Iterable
# ------------------------------------------

print("DICTIONARY ITERATION")

student = {
    "name": "Saif",
    "age": 22,
    "city": "Sahiwal"
}

# Access dictionary keys
for key in student:
    print(key)

print()

# Access dictionary keys and values
for key, value in student.items():
    print(key, ":", value)

print()


# ------------------------------------------
# 7. Set as an Iterable
# ------------------------------------------

print("SET ITERATION")

skills = {"Python", "JavaScript", "React", "Node.js"}

for skill in skills:
    print(skill)

print()


# ------------------------------------------
# 8. Loop Variables
# ------------------------------------------

print("LOOP VARIABLES")

numbers = [10, 20, 30, 40, 50]

for number in numbers:
    print("Current number:", number)

print()


# ------------------------------------------
# 9. Calculate Sum Using For Loop
# ------------------------------------------

print("SUM OF NUMBERS")

numbers = [10, 20, 30, 40, 50]

total = 0

for number in numbers:
    total = total + number

print("Total:", total)

print()


# ------------------------------------------
# 10. Display Company Services
# ------------------------------------------

print("XENORIQ LABS SERVICES")

services = [
    "Web Development",
    "Full Stack Development",
    "AI and Machine Learning",
    "Flutter App Development"
]

for service in services:
    print("Our Service:", service)

print()


# ------------------------------------------
# 11. Calculate Total Marks
# ------------------------------------------

print("STUDENT MARKS")

marks = [85, 90, 78, 92, 88]

total_marks = 0

for mark in marks:
    total_marks += mark

print("Total Marks:", total_marks)
print("Number of Subjects:", len(marks))
print("Average Marks:", total_marks / len(marks))

print()


# ------------------------------------------
# 12. Final Example
# ------------------------------------------

print("PYTHON FOR LOOP LESSON COMPLETED!")