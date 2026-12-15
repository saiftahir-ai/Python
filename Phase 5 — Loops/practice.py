
# ==========================================
# Python Learning
# Topic: Enumerate Function
# File: 38-python-enumerate.py
# ==========================================


# Example 1: Basic Enumerate

students = ["Ali", "Ahmed", "Saif", "Usman"]

for index, student in enumerate(students):
    print(index, student)


# Example 2: Enumerate Starting From 1

fruits = ["Apple", "Banana", "Mango", "Orange"]

for index, fruit in enumerate(fruits, start=1):
    print(index, fruit)


# Example 3: Enumerate with Strings

name = "Python"

for index, character in enumerate(name):
    print(index, character)


# Example 4: Enumerate with Tuple

colors = ("Red", "Green", "Blue")

for index, color in enumerate(colors):
    print(index, color)


# Example 5: Enumerate with Custom Starting Index

subjects = ["Python", "C++", "JavaScript"]

for index, subject in enumerate(subjects, start=10):
    print(index, subject)


# Example 6: Enumerate with If Statement

marks = [85, 45, 90, 35, 75]

for index, mark in enumerate(marks, start=1):

    if mark >= 50:
        print("Student", index, "- Passed")

    else:
        print("Student", index, "- Failed")


# Example 7: Enumerate with List

students = ["Ali", "Ahmed", "Saif", "Usman"]

print("\nStudent List:")

for index, student in enumerate(students, start=1):
    print(f"{index}. {student}")


# Example 8: Searching Using Enumerate

numbers = [10, 20, 30, 40, 50]

search_number = 30

for index, number in enumerate(numbers):

    if number == search_number:
        print("Number found!")
        print("Index:", index)
        print("Value:", number)
        break

else:
    print("Number not found!")


print("\nProgram Completed Successfully!")