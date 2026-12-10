# ------------------------------------------
# 1. Basic Break Statement
# ------------------------------------------

print("BASIC BREAK STATEMENT")

for number in range(1, 11):

    if number == 5:
        break

    print(number)

print()


# ------------------------------------------
# 2. Break with a For Loop
# ------------------------------------------

print("BREAK WITH FOR LOOP")

for number in range(1, 21):

    if number == 10:
        print("Loop stopped at 10!")
        break

    print(number)

print()


# ------------------------------------------
# 3. Break with a While Loop
# ------------------------------------------

print("BREAK WITH WHILE LOOP")

number = 1

while number <= 10:

    if number == 6:
        break

    print(number)
    number += 1

print()


# ------------------------------------------
# 4. Break with a List
# ------------------------------------------

print("BREAK WITH LIST")

students = ["Saif", "Ali", "Ahmed", "Usman", "Hamza"]

for student in students:

    if student == "Ahmed":
        break

    print(student)

print()


# ------------------------------------------
# 5. Search for a Number
# ------------------------------------------

print("SEARCH FOR A NUMBER")

numbers = [10, 20, 30, 40, 50]

for number in numbers:

    if number == 30:
        print("Number found:", number)
        break

    print("Checking:", number)

print()


# ------------------------------------------
# 6. Search for a Programming Language
# ------------------------------------------

print("SEARCH FOR A LANGUAGE")

languages = ["Python", "JavaScript", "C++", "Java"]

for language in languages:

    if language == "C++":
        print("Language found:", language)
        break

    print("Checking:", language)

print()


# ------------------------------------------
# 7. Break with User Input
# ------------------------------------------

print("USER INPUT")

while True:

    user_input = input("Enter a number (0 to stop): ")

    if user_input == "0":
        print("Loop stopped!")
        break

    print("You entered:", user_input)

print()


# ------------------------------------------
# 8. Password Checking
# ------------------------------------------

print("PASSWORD CHECKING")

correct_password = "python123"

while True:

    password = input("Enter your password: ")

    if password == correct_password:
        print("Access Granted!")
        break

    print("Incorrect password. Try again.")

print()


# ------------------------------------------
# 9. Display Xenoriq Labs Services
# ------------------------------------------

print("XENORIQ LABS SERVICES")

services = [
    "Web Development",
    "Full Stack Development",
    "AI and Machine Learning",
    "Flutter App Development"
]

for service in services:

    if service == "AI and Machine Learning":
        print("Target service found!")
        break

    print(service)

print()


# ------------------------------------------
# 10. Break with Nested Loops
# ------------------------------------------

print("BREAK WITH NESTED LOOPS")

for row in range(1, 4):

    for column in range(1, 4):

        if column == 3:
            break

        print("Row:", row, "Column:", column)

print()