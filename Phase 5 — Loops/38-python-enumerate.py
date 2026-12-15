# Example 1: Basic Enumerate

students = [ 'Ali', 'Ahmad', 'Saif', 'Usman']

for index, student in enumerate(students):
    print(index, student)

print("End of Example 1: Basic Enumerate")
print()

# Example 2: Enumerate Starting From 1

fruits = ["Apple", "Banana", "Mango", "Orange"]

for index, fruit in enumerate(fruits, start=1):
    print(index, fruit)

print("End of Example 2: Enumerate Starting From 1")
print()

# Example 3: Enumerate with Strings

name = 'Python'

for index, character in enumerate(name):
    print(index, character)

print("End of Example 3: Enumerate with Strings")
print()

# Example 4: Enumerate with Tuple

colors = ("Red", "Green", "Blue")

for index, color in enumerate(colors):
    print(index, color)

print("End of Example 4: Enumerate with Tuple")
print()


# Example 5: Enumerate with Custom Starting Index

subjects = ["Python", "C++", "JavaScript"]

for index, subject in enumerate(subjects, start=10):
    print(index, subject)

print('End of Example 5: Enumerate with Custom Starting Index')
print()


# Example 6: Enumerate with If Statement

marks = [85, 45, 90, 35, 75]

for index, mark in enumerate(marks, start=1):

    if mark >= 50:
        print("Student", index, "- Passed")

    else:
        print("Student", index, "- Failed")

print("End of Example 6: Enumerate with If Statement")
print()


# Example 7: Enumerate with List

students = ["Ali", "Ahmed", "Saif", "Usman"]

print("\nStudent List:")

for index, student in enumerate(students, start=1):
    print(f"{index}. {student}")

print("End of Example 7: Enumerate with List")
print()


# Example 8: Searching Using Enumerate

numbers = [10, 20, 30, 40, 50]

search_number = 60

for index, number in enumerate(numbers):

    if number == search_number:
        print("Number found!")
        print("Index:", index)
        print("Value:", number)
        break

else:
    print("Number not found!")