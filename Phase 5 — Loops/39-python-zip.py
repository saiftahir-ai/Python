# Example 1: Zip with Two Lists

names = ["Ali", "Ahmed", "Saif"]

marks = [85, 90, 95]

for name, mark in zip(names, marks):
    print(name, mark)


# Example 2: Zip with Three Lists

names = ["Ali", "Ahmed", "Saif"]

ages = [18, 20, 19]

cities = ["Lahore", "Karachi", "Sahiwal"]

for name, age, city in zip(names, ages, cities):
    print(name, age, city)


# Example 3: Convert Zip into List

fruits = ["Apple", "Mango", "Orange"]

prices = [100, 150, 200]

result = zip(fruits, prices)

print(list(result))


# Example 4: Zip with Different Length Lists

students = ["Ali", "Ahmed", "Saif", "Usman"]

marks = [80, 90]

for student, mark in zip(students, marks):
    print(student, mark)


# Example 5: Zip with Strings

letters = "ABC"

numbers = "123"

for letter, number in zip(letters, numbers):
    print(letter, number)


# Example 6: Zip with If Statement

names = ["Ali", "Ahmed", "Saif"]

marks = [85, 40, 95]

for name, mark in zip(names, marks):

    if mark >= 50:
        print(name, "- Passed")

    else:
        print(name, "- Failed")


# Example 7: Create a Dictionary Using Zip

keys = ["name", "age", "city"]

values = ["Saif", 20, "Sahiwal"]

student = dict(zip(keys, values))

print(student)


# Example 8: Student Result System

students = ["Ali", "Ahmed", "Saif", "Usman"]

marks = [75, 45, 88, 60]

print("\nSTUDENT RESULT REPORT")
print("---------------------")

for student, mark in zip(students, marks):

    if mark >= 50:
        result = "Pass"

    else:
        result = "Fail"

    print(f"Name: {student} | Marks: {mark} | Result: {result}")